---
doc_id: 1e4a7cf25eeb
source: 00_raw/02_MITSUBISHI/bcnp59991177ec_add46ffaee59.pdf
pages: 1
---

<!-- page: 1 -->
BCN-P5999-1177-C(2311)

SW1DNN-SCMPTP SW1DNN-SCPMRP

**位置決め通信プロトコル支援ツール**
**インストール手順書**

**ご使用の前にお読みください**

ご使用になる前に，本資料をお読みください。お読みになった後は，いつでも使用
できるように大切に保管してください。また，本製品のユーザが代わる場合も，必
ず最終ユーザのお手元に届くようお願いいたします。
使用時の注意事項については，下記を参照してください。

 本書の内容の一部または全部を当社に断りなく，いかなる形でも転載または複製

することは，固くお断りします。
 本書の記述内容はソフトウェア，ハードウェアの改訂に追従するように努力して

おりますが，やむなく同期できない場合も生じます。
 本書に記載されている内容はお断りなしに変更することがありますのでご了承く

ださい。

**Predefined Protocol Support Tool**
**For Positioning**
**Installation Instructions**

**Before Using the Product**

Please read this document before use. Keep the document in a safe place for future
reference. Make sure that the end users read the document.
For the precautions on using, refer to the following manuals.

 Reprinting or reproducing the part or all of the contents of this document in any

form for any purpose without the permission of Mitsubishi Electric Corporation is
strictly forbidden.
 Although we have made the utmost effort to follow the revisions of the software

and hardware, in some cases, unsynchronized matter may occur.
 The information in this document may be subject to change without notice.

**1.** **Operating Environment**

**2.** **Installation and Uninstallation**

**2.1** **Confirm before installation**

- Log on to the personal computer as an administrator.

- Close all running applications before installation. If the product is installed while other
applications are running, it may not operate normally.

**2.2** **Installation**

_**1.**_ Unzip the compressed folder.
_**2.**_ Double-click 'setup.exe' in the unzipped folder to start installation.
_**3.**_ Select or enter the necessary information by following the on-screen instructions.

**2.3** **Uninstallation**

Uninstall the tool from the control panel of Windows.
**3.** **Installation of USB driver**

In order to communicate with a CPU module via USB, a USB driver needs to be
installed.
When a CPU module can not communicate via USB, refer to the following manual to
install a USB driver.
GX Works3 Operating Manual [SH-081215ENG]
GX Works2 Version 1 Operating Manual (Common) [SH-080779ENG]

Microsoft and Windows are trademarks of the Microsoft group of companies.
Intel is either a registered trademark or a trademark of Intel Corporation in the United
States and/or other countries.
The company names, system names and product names mentioned in this manual
are either registered trademarks or trademarks of their respective companies.
In some cases, trademark symbols such as ' [] ' or ' [] ' are not specified in this manual.

〒100-8310 東京都千代田区丸の内2-7-3（東京ビル）

HEAD OFFICE: TOKYO BLDG., 2-7-3, MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN
NAGOYA WORKS: 1-14, YADA-MINAMI 5-CHOME, HIGASHI-KU, NAGOYA 461-8670, JAPAN

|1. 動作環境|||
|---|---|---|
|項目||内容<br>|
|パソコン本体<br>CPU<br>必要メモリ||MicrosoftWindowsが動作するパーソナルコンピュータ<br>|
|パソコン本体<br>CPU<br>必要メモリ|CPU|Intel Core 2 Duo 2GHz以上推奨|
|パソコン本体<br>CPU<br>必要メモリ|必要メモリ|OSが64ビット版の場合: 2GB以上推奨<br>OSが32ビット版の場合: 1GB以上推奨|
|ハードディスク<br>空き容量||インストール時: HDの空き容量4GB以上<br>動作時: 仮想メモリの空き容量512MB以上|
|ディスプレイ||解像度1024768ドット以上|
|OS*1<br>(日本語版，<br>英語版，<br>中国語簡体字版)||• Windows 11 (Home, Pro, Enterprise, Education)<br>• Windows 10 (Home, Pro, Enterprise, Education, IoT Enterprise)|
|.NET Framework||• .NET Framework 4.0以上|
|必須ソフトウェ<br>アパッケージ||• SW1DNN-SCMPTP: GX Works3 Version 1.055H以降<br>• SW1DNN-SCPMRP: GX Works2 Version 1.20W以降|

*1 OSとツールの表示言語が異なる場合は，正常に表示できない場合があります。
表示言語については下記を参照してください。
 位置決め通信プロトコル支援ツールオペレーティングマニュアル

- Windows 10では，.NET Framework 3.5(.NET 2.0および3.0を含む)および.NET
Framework 4.6 Advanced Servicesが無効化されている場合，有効化する必要があり
ます。テクニカルニュースNo. FA-D-0207を参照してください。

- 下記の機能を使用した場合，本製品は正常に動作しない可能性があります。
      - Windows互換モードでのアプリケーション起動
      - ユーザ簡易切替え
      - リモートデスクトップ
      - タッチ機能
      - クライアントHyper-Vなどの仮想環境
      - タブレットモード
      - 仮想デスクトップ
      - 統合書き込みフィルター
      - テキストカーソルインジケーター

- 下記の場合，本製品の画面が正常に動作しない可能性があります。
      - 画面上のテキストやその他の項目のサイズが100％(96 DPI，9ptなど)以外の

場合
詳細は下記を参照してください。
 位置決め通信プロトコル支援ツールオペレーティングマニュアル
      - 動作中に画面の解像度を変更した場合
      - 動作中にWindowsのテーマを変更した場合
      - マルチディスプレイに設定した場合

- Windowsファイアウォールの設定が有効な場合，Ethernet経由でのCPUアクセスが
正常に動作しない可能性があります。Windows 7の「Guest」アカウントで使用し
ている場合は，Windowsファイアウォールの設定を無効にしてください。

- 本製品では小数点を表す記号としてピリオド(.)を使用します。コントロールパネル
の「小数点の記号」の設定にかかわらず，小数点を入力するときはピリオドを入力
してください。

用于定位的通信协议支持工具
安装步骤说明书

使用前请务必阅读

使用前请务必阅读本资料。阅读后请妥善保管，以便随时使用。此外，本产品的用户
发生变更时，请务必将本资料转交给最终用户。
关于使用时的注意事项，请参照以下手册。

本说明书相关注意事项

 未经三菱电机株式会社许可，禁止以任何形式转载或复制本说明书的部分或全部内

容。
 本说明书的记载内容尽量跟随软件、硬件的改版进程，但仍有可能无法完全同步。
 本说明书中记载的内容可能在事先未知会的情况下进行更改，敬请谅解。

1. 运行环境

**2.** **インストール・アンインストール**

**2.1** **インストール前に確認してください**

- パソコンへは，「管理者」または「Administrator」のユーザとしてログオンしてく
ださい。

- インストールを行う前に， 動作させているすべてのアプリケーションを終了させて
ください。他のアプリケーションが動作している状態でインストールすると，製品
が正常に動作しない場合があります。

**2.2** **インストール手順**

_**1.**_ 入手した圧縮ファイルを解凍します。
_**2.**_ 解凍されたフォルダー内の「setup.exe」をダブルクリックし，インストーラを起
動します。
_**3.**_ 画面の指示に従って必要事項を選択または入力します。

**2.3** **アンインストール手順**

Windowsのコントロールパネルからアンインストールしてください。

**3.** **USBドライバのインストール手順**

CPUユニットとUSB通信を行うには，USBドライバのインストールが必要になります。
CPUユニットとUSB通信ができない場合，下記を参照し，USBドライバをインストー
ルしてください。
 GX Works3 オペレーティングマニュアル [SH-081214]
 GX Works2 Version 1 オペレーティングマニュアル （共通編）[SH-080730]

MicrosoftおよびWindowsは，マイクロソフトグループの企業の商標です。
Intelは，米国およびその他の国におけるIntel Corporationの登録商標または商標で
す。
本文中における会社名，システム名，製品名などは，一般に各社の登録商標または
商標です。
本文中で，商標記号( [], [] )は明記していない場合があります。

2. 安装·卸载

2.1 安装前请确认

- 安装至个人计算机时，请以“管理员”或“Administrator”权限的用户进行登录。

- 安装前，请结束所有运行的应用程序。如果在其他应用程序运行的状态下进行安装，
有可能导致产品无法正常运行。

2.2 安装步骤

_**1.**_ 将取得的压缩文件解压缩。
_**2.**_ 双击解压缩的文件夹中的“setup.exe”，启动安装程序。
_**3.**_ 请按照画面指示选择或输入必要事项。

2.3 卸载步骤

应通过Windows的控制面板进行卸载。

3. USB驱动程序的安装步骤

与CPU模块进行USB通信时，需要安装USB驱动程序。
无法与CPU模块进行USB通信时，请参照以下手册，安装USB驱动程序。
 GX Works3操作手册 [SH-081271CHN]
 GX Works2 Version 1操作手册(公共篇) [SH-080932CHN]

Microsoft and Windows are trademarks of the Microsoft group of companies.
Intel is either a registered trademark or a trademark of Intel Corporation
in the United States and/or other countries.
The company names, system names and product names mentioned in this manual
are either registered trademarks or trademarks of their respective companies.
In some cases, trademark symbols such as‘ [] ’or‘ [] ’are not specified in
this manual.

*1 When the display language differs between the operating system and the tool,
texts may not be displayed properly.
For details on the display language, refer to the following manual.
Predefined Protocol Support Tool For Positioning Operating Manual

- For Windows 10, if .NET Framework 3.5 (including .NET 2.0 and 3.0) or .NET
Framework 4.6 Advanced Services is invalid, it needs to be valid. Refer to
TECHNICAL BULLETIN No. FA-A-0207.

- When the following functions are used, this product may not run properly.
   - Application start-up in Windows compatibility mode
    - Fast user switching
   - Remote desktop
    - Touch function
   - Virtual environment such as Client Hyper-V
   - Tablet mode
    - Virtual Desktops
    - Unified Write Filter
    - Text cursor indicator

- In the following cases, the screen of this product may not work properly.
    - The size of the text and other items in the screen is other than 100% (96 DPI,

9 pt etc.).
For details, refer to the following:
Predefined Protocol Support Tool For Positioning Operating Manual
    - The resolution of the screen is changed in operation.
   - Windows theme is changed in operation.
    - The multi-display is set.

- If the Windows firewall setting is enabled, accessing a CPU module via Ethernet may
not operate correctly. When using a Guest account in Windows 7, disable the
Windows firewall setting.

- In this product, the period (.) is used as the symbol of the decimal point. Regardless
of the setting of "Decimal symbol" on the control panel, use the period when enter
the decimal point.

|项目||内容|
|---|---|---|
|个人计算机<br>CPU<br>必要内存||基于Microsoft Windows 下运行的个人计算机<br>|
|个人计算机<br>CPU<br>必要内存|CPU|建议Intel Core 2 Duo 2GHz以上|
|个人计算机<br>CPU<br>必要内存|必要内存|64位版操作系统时：建议2GB以上<br>32位版操作系统时：建议1GB以上|
|硬盘可用空间||安装时：硬盘的可用空间4GB 以上<br>运行时：虚拟存储器的可用空间512MB以上|
|显示器||分辨率1024×768像素以上|
|.NET Framework||.NET Framework 4.0以上|
|OS*1<br>（日语版、<br>英语版、<br>简体中文版）||• Windows 11 (Home、Pro、Enterprise、Education)<br>• Windows 10(Home、Pro、Enterprise、Education、IoT<br>Enterprise)|
|必要软件包||• SW1DNN-SCMPTP: GX Works3 Version 1.055H及以后<br>• SW1DNN-SCPMRP: GX Works2 Version 1.24A及以后|

*1 操作系统与工具的显示语言不同时，可能无法正常显示。
关于显示语言，请参阅以下手册。
 用于定位的通信协议支持工具操作手册

- Windows 10环境下，.NET Framework 3.5 （包括.NET 2.0和3.0）及.NET Framework
4.6 Advanced Services被禁用时，需要启用。请参照技术简讯No. FA-A-0207 （英语
版）。

- 如果使用下述功能，有可能导致本产品无法正常运行。
•Windows兼容模式下的应用程序启动
•用户简易切换
•远程桌面
•触控功能
•客户端Hyper-V等虚拟环境
•平板模式
•虚拟桌面
•统一写入筛选器
•文本光标指示器

- 下述情况下，有可能导致本产品的画面无法正常运行。
•画面中的文本与其他项目等的尺寸为100％（96 DPI，9pt等）以外时

关于详细内容，请参照以下手册。
 用于定位的通信协议支持工具操作手册
•在运行中更改了画面的分辨率时
•在运行中更改了Windows的主题时
•设置为多屏显示时

- 启用Windows防火墙的设置时，通过以太网对CPU的访问有可能无法正常运行。
Windows 7以来宾帐户登录时，应禁用Windows防火墙的设置。

- 本产品使用点号（.）表示小数点。无论控制面板的“小数点”的设置如何，输入小
数点时应输入（.）。
