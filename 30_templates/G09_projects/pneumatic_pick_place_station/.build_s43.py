from pathlib import Path
import json

root = Path(__file__).parent
id = root.name
inputs = 'EStopOK StopOK StartPB ResetPB AutoMode PartPresent PartType XHome XExtended ZUp ZDown GripOpen GripClosed RejectHome RejectExtended TrayFull PressureOK'.split()
outputs = 'XExtend XRetract ZValveDown ZValveUp GripValveClose GripValveOpen RejectExtend RunLamp StopLamp Alarm AutoLamp Beep'.split()
states = 'Idle WaitPart PickDown CloseGrip Lift Traverse PlaceDown OpenGrip Raise ReturnX PushReject RetractReject Complete WaitClear'.split()
internal = states + 'Initialized StartPrev ResetPrev StartPulse ResetPulse Home SensorFault Timeout TrayFault RawFault ResetAllowed MasterEnable StopReq RunAuto PartGood CycleActive'.split()
moves = [
    ('PickDown','CloseGrip','ZDown','XHome GripOpen RejectHome'),
    ('CloseGrip','Lift','GripClosed','XHome ZDown RejectHome'),
    ('Lift','Traverse','ZUp','XHome GripClosed RejectHome'),
    ('Traverse','PlaceDown','XExtended','ZUp GripClosed RejectHome'),
    ('PlaceDown','OpenGrip','ZDown','XExtended GripClosed RejectHome'),
    ('OpenGrip','Raise','GripOpen','XExtended ZDown RejectHome'),
    ('Raise','ReturnX','ZUp','XExtended GripOpen RejectHome'),
    ('ReturnX',None,'XHome','ZUp GripOpen RejectHome'),
    ('PushReject','RetractReject','RejectExtended','XHome ZUp GripOpen'),
    ('RetractReject','Complete','RejectHome','XHome ZUp GripOpen'),
]
def contact(x):
    return {'op':'contact','ref':x.lstrip('!'),'negated':x.startswith('!')} if isinstance(x,str) else x
def group(op, items):
    return contact(items[0]) if len(items)==1 else {'op':op,'children':[contact(x) for x in items]}
def A(*items): return group('series',items)
def O(*items): return group('parallel',items)
rungs = []
def add(comment, action):
    rungs.append(dict(id=f'r{len(rungs)+1:03}',comment=comment,action=action))
def coil(target, condition, mode='normal', comment=None):
    add(comment or target,dict(kind='coil',target=target,mode=mode,condition=contact(condition)))
def ton(instance, condition, preset_ms):
    add('Giám sát '+instance,dict(kind='ton',instance=instance,input=contact(condition),preset_ms=preset_ms))
coil('Idle','!Initialized','set','Khởi tạo Idle')
coil('StartPulse',A('Initialized','StartPB','!StartPrev'))
coil('ResetPulse',A('Initialized','ResetPB','!ResetPrev'))
coil('StartPrev','StartPB')
coil('ResetPrev','ResetPB')
coil('Home',A('XHome','ZUp','GripOpen','RejectHome'))
coil('SensorFault',O(A('XHome','XExtended'),A('ZUp','ZDown'),A('GripOpen','GripClosed'),A('RejectHome','RejectExtended'),A(O('WaitPart','WaitClear','Complete'),'!Home')))
for step, *_ in moves: ton('T_'+step,step,8000)
ton('T_CloseDwell',A('CloseGrip','GripClosed'),300)
ton('T_OpenDwell',A('OpenGrip','GripOpen'),300)
ton('T_RejectDwell',A('RetractReject','RejectHome'),1000)
coil('Timeout',O(*(f'T_{s}.Q' for s,*_ in moves)))
coil('TrayFault',A('TrayFull',O(A('WaitPart','PartPresent','PartType'),A('PartGood',O('PickDown','CloseGrip','Lift','Traverse','PlaceDown','OpenGrip')))))
coil('RawFault',O('!EStopOK','!PressureOK','SensorFault','Timeout','TrayFault'))
coil('ResetAllowed',A('ResetPulse','Idle','Home','StopOK','!StartPB','!RawFault','!TrayFull'))
coil('Alarm',O('RawFault',A('Alarm','!ResetAllowed')),comment='Lỗi ưu tiên, tự giữ đến Reset hợp lệ')
coil('MasterEnable','!Alarm')
coil('Idle','!MasterEnable','set','Hủy chu trình khi mất cho phép')
for step in states[1:]: coil(step,'!MasterEnable','reset','Hủy '+step+' khi lỗi')
coil('StopReq',A('!Idle',O('StopReq','!StopOK',A('RunAuto','!AutoMode'))))
edges = []
def edge(source,dest,conditions,name=None):
    name = name or 'Go'+source
    internal.append(name)
    edges.append((source,dest,name))
    coil(name,A(source,*conditions),comment='Chốt điều kiện chuyển '+source+' sang '+dest)
edge('Idle','WaitPart',['MasterEnable','StopOK','StartPulse','Home'],'GoStart')
edge('WaitPart','Idle',['StopReq'],'GoCancelWait')
edge('WaitPart','PickDown',['!StopReq','PartPresent','Home'],'GoPick')
for step,dest,target,guard in moves:
    cond = [target,*guard.split()]
    dwell = {'CloseGrip':'T_CloseDwell.Q','OpenGrip':'T_OpenDwell.Q','RetractReject':'T_RejectDwell.Q'}.get(step)
    if dwell: cond.append(dwell)
    if step == 'ReturnX':
        edge(step,'Complete',[*cond,'PartGood'],'GoGood')
        edge(step,'PushReject',[*cond,'!PartGood'],'GoReject')
    else: edge(step,dest,cond)
edge('Complete','WaitClear',['RunAuto','!StopReq'],'GoRepeat')
edge('Complete','Idle',[O('!RunAuto','StopReq')],'GoEnd')
edge('WaitClear','Idle',['StopReq'],'GoCancelClear')
edge('WaitClear','WaitPart',['!StopReq','!PartPresent','Home'],'GoRearm')
coil('RunAuto',O(A('GoStart','AutoMode'),A('RunAuto','!Idle')))
coil('PartGood',O(A('GoPick','PartType'),A('PartGood','!GoPick','!Idle')))
for source,dest,g in edges:
    coil(dest,g,'set','SET '+dest)
    coil(source,g,'reset','RST '+source)
coil('CycleActive','!Idle')
for name,count in [('TotalCount','Complete'),('GoodCount',A('Complete','PartGood')),('RejectCount',A('Complete','!PartGood'))]:
    add('Đếm '+name,dict(kind='math',operator='ADD',in1=name,in2={'type':'DINT','value':1},out=name,condition=contact(count)))
    add('Bão hòa '+name,dict(kind='move',src={'type':'DINT','value':32767},dst=name,condition={'op':'compare','operator':'GT','in1':name,'in2':{'type':'DINT','value':32767}}))
def out(name,step,guard,opp=None):
    coil(name,A('MasterEnable',step,*guard.split(),*(['!'+opp] if opp else [])),comment='Lệnh '+name+' có liên động')
out('XExtend','Traverse','ZUp GripClosed RejectHome','XRetract')
out('XRetract','ReturnX','ZUp GripOpen RejectHome','XExtend')
out('ZValveDown',O(A('PickDown','XHome','GripOpen'),A('PlaceDown','XExtended','GripClosed')),'RejectHome','ZValveUp')
out('ZValveUp',O(A('Lift','XHome','GripClosed'),A('Raise','XExtended','GripOpen')),'RejectHome','ZValveDown')
out('GripValveClose','CloseGrip','XHome ZDown RejectHome','GripValveOpen')
out('GripValveOpen','OpenGrip','XExtended ZDown RejectHome','GripValveClose')
out('RejectExtend','PushReject','XHome ZUp GripOpen')
coil('RunLamp','CycleActive')
coil('StopLamp','Idle')
coil('AutoLamp','AutoMode')
coil('Beep','Complete')
coil('Initialized',O('Initialized','!Initialized'))
variables = []
bindings = {}
def var(name,typ,role,addr):
    variables.append(dict(name=name,type=typ,role=role,retentive=False,**({'initial':False} if typ=='BOOL' else {})))
    bindings[name]=addr
for i,n in enumerate(inputs): var(n,'BOOL','input',f'X{i:03o}')
for i,n in enumerate(outputs): var(n,'BOOL','output',f'Y{i:03o}')
for i,n in enumerate(internal): var(n,'BOOL','internal',f'M{i}')
for i,n in enumerate(['T_'+s for s,*_ in moves]+['T_CloseDwell','T_OpenDwell','T_RejectDwell']): var(n,'TON','instance',f'T{i}')
for i,n in enumerate(['TotalCount','GoodCount','RejectCount']): var(n,'DINT','internal',f'D{i*2}')
sources=[dict(doc_id=d,page_start=a,page_end=b) for d,a,b in [
    ('6c11a7ce365e',1,1),('6c11a7ce365e',3,3),('6c11a7ce365e',5,5),('6c11a7ce365e',7,7),
    ('42ccf0ec3a21',90,109),('42ccf0ec3a21',185,204),('42ccf0ec3a21',216,217),
    ('42ccf0ec3a21',251,253),('42ccf0ec3a21',273,276),('42ccf0ec3a21',656,657),
    ('31932c6bc71b',55,56),('31932c6bc71b',230,231),('2858fe1bb0a9',82,82),('2858fe1bb0a9',201,206),('2858fe1bb0a9',214,214),('2858fe1bb0a9',219,220),('63b123cc9026',26,26),('63b123cc9026',40,41)]]
program=dict(schema_version='1.1',id=id,title='Trạm gắp đặt và phân loại khí nén',profile='analog_v1',
    scan=dict(execution='top_to_bottom_immediate',startup='cold_nonretentive'),variables=variables,
    bindings=dict(mitsubishi_fx3u=bindings),rungs=rungs,sources=sources,assumptions=[
        'Mẫu học tập và sa bàn. Mạch E-Stop, bảo vệ, khóa chéo và chống rơi độc lập với PLC.',
        'Van X/Z/kẹp hai cuộn 5/3 trung vị khóa; Z có chống rơi và kẹp có giữ cơ khí độc lập. Pusher van đơn hồi lò xo. OFF không bảo đảm giữ vị trí hay giữ vật khi mất khí.',
        'Home xác nhận thủ công sau sự cố; không tự chạy về gốc. EStopOK, PressureOK, StopOK TRUE khi khỏe.',
        'AutoMode FALSE là chu kỳ đơn; mất AutoMode yêu cầu dừng cuối chu kỳ. Stop thường dừng cuối chu kỳ hoặc ngay khi chờ phôi.',
        'Mỗi chuyển động có TON 8 s riêng. Đóng/mở kẹp ổn định 300 ms, pusher về gốc 1 s. Lỗi ưu tiên.',
        'Phôi phải rời PartPresent giữa hai chu kỳ Auto. Bộ đếm DINT không lưu, bão hòa 32767.'
    ])
def save(name,data):
    (root/name).write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
save('program.ladder.json',program)
all_off=dict.fromkeys(outputs[:7],False)
healthy=dict.fromkeys('EStopOK PressureOK StopOK XHome ZUp GripOpen RejectHome'.split(),True)
def S(i=None,e=None,n=1): return {'in':i or {},'scans':n,'expect_each':{k.replace('.CV',''):v for k,v in (e or {}).items()}}
def start(auto=False,**extra):
    return [S({**healthy,'AutoMode':auto,**extra},{'Idle':True,'Alarm':False,**all_off}),S({'StartPB':True},{'WaitPart':True,'RunAuto':auto}),S({'StartPB':False},{'WaitPart':True})]
def pick(good=True): return S({'PartPresent':True,'PartType':good},{'PickDown':True,'ZValveDown':True,'PartGood':good})
def full(good=True, count=1):
    steps=[pick(good),
        S({'ZUp':False,'ZDown':True},{'CloseGrip':True,'GripValveClose':True}),
        S({'GripOpen':False,'GripClosed':True},{'CloseGrip':True},3),
        S({}, {'Lift':True,'ZValveUp':True}),
        S({'ZDown':False,'ZUp':True},{'Traverse':True,'XExtend':True}),
        S({'XHome':False,'XExtended':True},{'PlaceDown':True,'ZValveDown':True}),
        S({'ZUp':False,'ZDown':True},{'OpenGrip':True,'GripValveOpen':True}),
        S({'GripClosed':False,'GripOpen':True},{'OpenGrip':True},3),
        S({}, {'Raise':True,'ZValveUp':True}),
        S({'ZDown':False,'ZUp':True},{'ReturnX':True,'XRetract':True}),
        S({'XExtended':False,'XHome':True},{'Complete':True,'Beep':True,'TotalCount.CV':count,'GoodCount.CV':count,'RejectCount.CV':0} if good else {'PushReject':True,'RejectExtend':True})]
    if not good:
        steps.extend([S({'RejectHome':False,'RejectExtended':True},{'RetractReject':True,'RejectExtend':False}),
            S({'RejectExtended':False,'RejectHome':True},{'RetractReject':True},10),
            S({}, {'Complete':True,'Beep':True,'TotalCount.CV':count,'GoodCount.CV':0,'RejectCount.CV':count})])
    return steps
cases=[]
def case(name,steps): cases.append(dict(name=name,steps=steps))
case('Chu kỳ đơn phôi tốt',start()+full()+[S({}, {'Idle':True,'Beep':False,'TotalCount.CV':1,**all_off},5)])
case('Chu kỳ đơn phôi loại',start()+full(False)+[S({}, {'Idle':True,'RejectCount.CV':1,**all_off})])
case('Auto chờ phôi rời rồi chạy phôi mới',start(True)+full()+[S({}, {'WaitClear':True,**all_off},3),S({'PartPresent':False},{'WaitPart':True})]+full(True,2)+[S({}, {'WaitClear':True,'TotalCount.CV':2})])
case('Dừng khi chờ phôi',start(True)+[S({'StopOK':False,'PartPresent':True,'PartType':True},{'Idle':True,**all_off}),S({'StopOK':True},{'Idle':True,**all_off})])
f=full()
case('Dừng giữa chu kỳ',start(True)+f[:1]+[S({'StopOK':False},{'PickDown':True,'StopReq':True}),S({'StopOK':True},{'PickDown':True,'StopReq':True})]+f[1:]+[S({}, {'Idle':True,**all_off})])
case('Đổi Auto sang đơn cuối chu kỳ',start(True)+f[:1]+[S({'AutoMode':False},{'StopReq':True,'PickDown':True}),S({'AutoMode':True},{'StopReq':True,'PickDown':True})]+f[1:]+[S({}, {'Idle':True,**all_off})])
case('Đơn sang Auto vẫn dừng cuối chu kỳ',start()+f[:1]+[S({'AutoMode':True},{'RunAuto':False,'PickDown':True})]+f[1:]+[S({}, {'Idle':True,**all_off})])
case('E-Stop giữa chuyển động, Home rồi Reset',start(True)+[pick(),S({'EStopOK':False,'ZUp':False},{'Idle':True,'Alarm':True,**all_off}),S({'EStopOK':True,'ResetPB':True},{'Idle':True,'Alarm':True,**all_off}),S({'ZUp':True,'ResetPB':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False,'Idle':True}),S({'ResetPB':False},{'Idle':True,**all_off})])
case('Timeout 8 giây và reset',start()+[pick(),S({}, {'PickDown':True,'Alarm':False},80),S({}, {'Idle':True,'Alarm':True,'Timeout':True,**all_off}),S({}, {'Alarm':True,'Timeout':False}),S({'ResetPB':True},{'Idle':True,'Alarm':False})])
case('Cold start giữ Start, Home thiếu, Stop đang nhấn',[S({**healthy,'StartPB':True},{'Idle':True}),S({}, {'Idle':True},3),S({'StartPB':False,'XHome':False},{'Idle':True}),S({'StartPB':True},{'Idle':True}),S({'StartPB':False,'XHome':True,'StopOK':False},{'Idle':True}),S({'StartPB':True},{'Idle':True}),S({'StartPB':False,'StopOK':True},{'Idle':True}),S({'StartPB':True},{'WaitPart':True})])
case('Mâu thuẫn cảm biến, reset khi lỗi vẫn tồn tại',start()+[pick(),S({'ZDown':True},{'Alarm':True,'SensorFault':True,'Idle':True,**all_off}),S({'ResetPB':True},{'Alarm':True}),S({'ResetPB':False,'ZDown':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False,'Idle':True})])
case('Khay đầy phôi tốt, phôi loại được phép',start()+[S({'PartPresent':True,'PartType':True,'TrayFull':True},{'Alarm':True,'Idle':True,'TrayFault':True,**all_off}),S({'ResetPB':True},{'Alarm':True}),S({'ResetPB':False,'TrayFull':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False}),S({'ResetPB':False,'StartPB':True,'PartPresent':False,'TrayFull':True},{'WaitPart':True}),S({'StartPB':False,'PartPresent':True,'PartType':False},{'PickDown':True,'Alarm':False})])
case('Mất khí, không reset khi Start giữ',start()+[pick(),S({'PressureOK':False},{'Idle':True,'Alarm':True,**all_off}),S({'PressureOK':True,'StartPB':True,'ResetPB':True},{'Idle':True,'Alarm':True}),S({'StartPB':False,'ResetPB':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False,'Idle':True})])
case('Chốt loại không đổi khi cảm biến đổi',start()+[pick(False),S({'PartType':True},{'PickDown':True,'PartGood':False}),S({'EStopOK':False},{'Alarm':True,'Idle':True})])
case('Dừng khi chờ phôi rời',start(True)+full()+[S({}, {'WaitClear':True}),S({'StopOK':False},{'Idle':True,**all_off})])
# Test từng cảm biến độc lập và từng liên động của mỗi chuyển động.
for a,b in [('XHome','XExtended'),('ZUp','ZDown'),('GripOpen','GripClosed'),('RejectHome','RejectExtended')]:
    case('Cặp cảm biến mâu thuẫn '+a+'/'+b,[S({**healthy,a:True,b:True},{'Idle':True,'SensorFault':True,'Alarm':True,**all_off})])
for n in ('XHome','ZUp','GripOpen','RejectHome'):
    case('Chặn Start khi thiếu '+n,[S({**healthy,n:False},{'Idle':True,'Home':False}),S({'StartPB':True},{'Idle':True,'Home':False,**all_off})])
case('Mất Home lúc chờ phôi',start()+[S({'XHome':False},{'Alarm':True,'SensorFault':True,'Idle':True,**all_off})])
case('Mất Home lúc chờ phôi rời',start(True)+full()+[S({}, {'WaitClear':True}),S({'XHome':False},{'Alarm':True,'SensorFault':True,'Idle':True,**all_off})])
case('Mất Home ở Complete',start()+full()+[S({'XHome':False},{'Alarm':True,'SensorFault':True,'Idle':True,**all_off})])
case('Reset cạnh mới với Stop nhả',start()+[S({'EStopOK':False},{'Alarm':True,'Idle':True}),S({'EStopOK':True,'StopOK':False,'ResetPB':True},{'Alarm':True,'Idle':True}),S({'StopOK':True},{'Alarm':True}),S({'ResetPB':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False,'Idle':True})])
case('Start bị chặn khi Alarm đang giữ',start()+[S({'EStopOK':False},{'Alarm':True,'Idle':True}),S({'EStopOK':True,'StartPB':True},{'Alarm':True,'Idle':True,**all_off})])
case('Khay đầy giữa chu kỳ tốt',start()+[pick(),S({'TrayFull':True},{'Alarm':True,'TrayFault':True,'Idle':True,**all_off})])
case('Khay đầy không có phôi',start(True,TrayFull=True)+[S({'PartType':True},{'WaitPart':True,'Alarm':False}),S({'PartPresent':True},{'Alarm':True,'Idle':True})])
case('Khay đầy không chặn phôi loại đang chạy',start(True,TrayFull=True)+full(False)+[S({}, {'WaitClear':True,'Alarm':False})])
case('Khay đầy không xóa lỗi cũ',start()+[S({'EStopOK':False},{'Alarm':True}),S({'EStopOK':True,'TrayFull':True,'ResetPB':True},{'Alarm':True}),S({'TrayFull':False,'ResetPB':False},{'Alarm':True}),S({'ResetPB':True},{'Alarm':False})])
case('Chốt phôi tốt khi PartType đổi',start()+[pick(),S({'PartType':False},{'PickDown':True,'PartGood':True})]+f[1:]+[S({}, {'Idle':True,'GoodCount':1,'RejectCount':0})])
case('Auto chuyển phôi tốt sang loại',start(True)+full()+[S({}, {'WaitClear':True}),S({'PartPresent':False},{'WaitPart':True})]+full(False,2)[:-1]+[S({}, {'Complete':True,'TotalCount':2,'GoodCount':1,'RejectCount':1}),S({}, {'WaitClear':True})])
case('Dừng khi Auto chờ phôi bằng đổi chế độ',start(True)+[S({'AutoMode':False},{'Idle':True,**all_off})])
case('Khởi động lại sau Stop',start(True)+[S({'StopOK':False},{'Idle':True}),S({'StopOK':True,'StartPB':True},{'WaitPart':True,'StopReq':False}),S({'StartPB':False,'PartPresent':True},{'PickDown':True})])
case('Cold start và giữ Reset',[S({**healthy,'ResetPB':True},{'Idle':True,'ResetPulse':False,'ResetAllowed':False}),S({}, {'ResetPulse':False,'ResetAllowed':False}),S({'ResetPB':False},{'ResetPulse':False}),S({'ResetPB':True},{'ResetPulse':True,'ResetAllowed':True})])
case('Reset không hợp lệ khi đang chạy hoặc còn lỗi',start()+[S({'ResetPB':True},{'WaitPart':True,'ResetAllowed':False}),S({'ResetPB':False,'EStopOK':False},{'Idle':True,'Alarm':True}),S({'ResetPB':True},{'ResetAllowed':False,'Alarm':True})])
case('Start trong chu kỳ không tái khởi động',start()+[pick(),S({'AutoMode':True,'StartPB':True},{'PickDown':True,'GoStart':False,'RunAuto':False})])
case('Stop ưu tiên khi phôi vừa rời',start(True)+full()+[S({}, {'WaitClear':True}),S({'StopOK':False,'PartPresent':False},{'Idle':True,**all_off})])
case('Xóa chốt loại khi Idle',start()+full()+[S({}, {'Idle':True}),S({}, {'Idle':True,'PartGood':False,'RunAuto':False})])
case('Khay đầy tại Idle chưa chấp nhận phôi',[S({**healthy,'PartPresent':True,'PartType':True,'TrayFull':True},{'Idle':True,'Alarm':False,'TrayFault':False}),S({'StartPB':True},{'WaitPart':True}),S({}, {'Idle':True,'Alarm':True,'TrayFault':True})])
entry_indices=[0,1,3,4,5,6,8,9,10,11]
pairs=dict([('XHome','XExtended'),('XExtended','XHome'),('ZUp','ZDown'),('ZDown','ZUp'),('GripOpen','GripClosed'),('GripClosed','GripOpen'),('RejectHome','RejectExtended'),('RejectExtended','RejectHome')])
reject=full(False)
timeouts=[]
for (step,dest,target,guard),entry in zip(moves,entry_indices):
    prefix=start()+reject[:entry+1]
    # Khi đích chưa tới, bước không được tự vượt; khi đích đã tới, từng liên động vẫn bắt buộc.
    guard_names=guard.split()
    steps=prefix+[S({}, {step:True,'Alarm':False})]
    for j,n in enumerate(guard_names):
        changes={target:True,pairs[target]:False,**dict.fromkeys(guard_names,True),n:False}
        dwell={'CloseGrip':4,'OpenGrip':4,'RetractReject':11}.get(step,1)
        steps.append(S(changes,{step:True,'Alarm':False,**all_off},dwell if j==0 else 1))
    case('Giám sát đích và từng liên động '+step,steps)
    at_target={target:True,**dict.fromkeys(guard_names,True)}
    case('Cold start với cảm biến ở vị trí '+step,[S({'EStopOK':True,'PressureOK':True,'StopOK':True,**at_target},{'Idle':True,'Alarm':False,**all_off,'TotalCount':0}),S({}, {'Idle':True,**all_off})])
    if step in ('PickDown','CloseGrip','Lift','Traverse','PlaceDown','OpenGrip'):
        case('Khay đầy tại '+step,start()+full()[:entry+1]+[S({'TrayFull':True},{'Idle':True,'Alarm':True,'TrayFault':True,**all_off})])
    if step in ('CloseGrip','OpenGrip','RetractReject'):
        case('E-Stop trùng scan hết dwell '+step,start()+reject[:entry+2]+[S({'EStopOK':False},{'Idle':True,'Alarm':True,**all_off,'TotalCount':0})])
    if step=='ReturnX':
        steps=start()+full()[:entry+1]+[S({}, {'ReturnX':True,'Alarm':False})]
        for n in guard_names:
            steps.append(S({target:True,pairs[target]:False,**dict.fromkeys(guard_names,True),n:False},{'ReturnX':True,'Alarm':False,**all_off}))
        case('Liên động nhánh phôi tốt',steps)
    if step!='PickDown':
        timeouts.append(dict(name='Timeout '+step,steps=prefix+[S({}, {step:True,'Alarm':False},80),S({}, {'Idle':True,'Alarm':True,'Timeout':True,**all_off,'TotalCount':0})]))
cases.extend(timeouts)
def exclusive(items):
    if len(items)<2: return []
    mid=len(items)//2
    left,right=items[:mid],items[mid:]
    return ['NOT (('+' OR '.join(left)+') AND ('+' OR '.join(right)+'))']+exclusive(left)+exclusive(right)
invariants=['('+' OR '.join(states)+') AND '+' AND '.join('('+part+')' for part in exclusive(states))]
invariants += ['NOT (('+' OR '.join(outputs[:7])+') AND NOT MasterEnable)']
invariants += ['NOT (XExtend AND XRetract)','NOT (ZValveDown AND ZValveUp)','NOT (GripValveClose AND GripValveOpen)','NOT (XExtend AND NOT ZUp)','NOT (XRetract AND NOT ZUp)','NOT (GripValveClose AND NOT ZDown)','NOT (GripValveOpen AND NOT ZDown)','NOT (Alarm AND MasterEnable)','NOT (Beep AND NOT Complete)','RunLamp == CycleActive','StopLamp == Idle','AutoLamp == AutoMode']
invariants += ['MasterEnable == (NOT Alarm)','CycleActive == (NOT Idle)','NOT (Alarm AND NOT Idle)','NOT (Complete AND NOT Beep)','NOT (RawFault AND NOT Alarm)','TotalCount >= 0','TotalCount <= 32767','GoodCount >= 0','RejectCount >= 0','GoodCount <= TotalCount','RejectCount <= TotalCount']
invariants += ['NOT (XExtend AND NOT Traverse)','NOT (XRetract AND NOT ReturnX)','NOT (ZValveDown AND NOT (PickDown OR PlaceDown))','NOT (ZValveUp AND NOT (Lift OR Raise))','NOT (GripValveClose AND NOT CloseGrip)','NOT (GripValveOpen AND NOT OpenGrip)','NOT (RejectExtend AND NOT PushReject)']
save('testcases.json',dict(template=id,scan_ms=100,note='Cold start mỗi ca; input giữ giá trị nếu không đổi.',invariants=invariants,cases=cases))
