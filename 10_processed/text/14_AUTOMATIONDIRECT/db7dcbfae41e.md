---
doc_id: db7dcbfae41e
source: 00_raw/14_AUTOMATIONDIRECT/ch3_a928f2965a7b.pdf
pages: 7
---

<!-- page: 1 -->
###### DEL MÓDULO H2-SERIO
#### (USANDO THINK & DO

En este capítulo...

- Descripción del H2–SERIO . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .3–2

- Cableado en RS-232 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .3–3

- Usando Think & Do para configurar parámetros de puerto serial .3–3

_Nota: Este capítulo se aplica solamente si usted está utilizando el WinPLC con Think &_
_Do Studio versión 6.0 o más nuevo. Use el apéndice B si usa el WinPLC con las_
_versiones 5.2 o 5.3 de Think & Do._
_Solamente los WinPLCs de Think & Do (H2-WPLC2-EN and H2-WPLC3-EN) permiten usar_
_el módulo H2-SERIO._

<!-- page: 2 -->
Descripción de módulo H2–SERIO

Propósito de este capítulo

_Este capítulo presenta el uso del módulo H2-SERIO usando el_
_WinPLC con Think & Do Studio, version 6.0 o más nuevo). el_
_apéndice B si usted está utilizando Think & Do versiones 5.2 o 5.3._

_Este capítulo no describirá detalladamente cómo construir un_
_proyecto o conectar con un WinPLC. Dependiendo de qué versión_
_de Think & Do you está usando, se puede encontrar información_
_adicional en el:_

_- Capítulo 2 de este manual, Operación del WinPLC Workbench_

_- Apéndice A de este manual, usando, usando la utilidad ESP_
_para configurar el WinPLC_

_- The Think & Do Studio Learning Guide, Capítulo 2._

_Los pasos básicos para usar este módulo son:_

_1. Instale el módulo H2-SERIO en la base._

_2. Aplique energía a la base._

_3. Abra Think & Do Studio._

_4. Seleccione el WinPLC como “target”._

_5. Conéctese con el WinPLC._

Agregue puertos seriales a su WinPLC

_El módulo H2-SERIO se coloca en la base DL205 y es usado exclusivamente con el_
_WinPLC para suministrar puertos seriales RS232 adicionales. El WinPLC se comunica con_
_el módulo H2–SERIO a través de la placa trasera de la base DL205._

Hasta diez puertos seriales

_El WinPLC tiene un puerto serial incorporado. También, usted puede agregar hasta nueve_
_puertos seriales adicionales para aplicaciones de Think & Do que requieren aparatos_
_seriales múltiples, tales como lectores de códigos de barras._

Configurando parámetros de comunicación usando Think & Do

_Use I/O View para configurar la velocidad, la paridad, los bits de datos y los bits de parada_
_para cada puerto. Escoja velocidades de comunicación a partir de 300 a 57.600 Bauds._
_Think & Do Studio permite que cada puerto sea designado como un esclavo de MODBUS_

_o aparato serial genérico. Cada puerto en el módulo H2-SERIO es capaz de hacer_
_handshake de hardware_

<!-- page: 3 -->
Cableado RS-232

Clavijas para los: ConectorRJ12
puertos del H2-SERIO (6P6C) hembra

_NOTA: El puerto serial en el WinPLC tiene una disposición de clavijas diferente que el del_
_módulo H2–SERIO. Vea la página 1–7 para la asignación de las clavijas del puerto serial_
_del WinPLC._

**H2-SERIO Specifications**

**Módulo tipo** _Módulo inteligente para uso con H2–WPLC2–EN_
**Máxima cantidad de módulos**
_3_
**soportados por un WinPLC**

**Cable recomendado** _Belden 9729 o equivalente_

**Conector** _RJ12_

**Consumo de corriente** _230mA @ 5VCC_

**Ambiente de operación** _0_ - _a 60_ - _C (32_ - _F a 140_ - _F), 5% a 95% Humedad_
_relativa (sin condensación)_

**Fabricante** _Host Engineering_

Usando Think & Do para configurar parámetros del
puerto serial

Instalando el H2-SERIO

_Instale el H2-WPLC1-EN o el H2-WPLC2-EN y_
_el módulo H2-SERIO en su base DL205. Vea_
_por favor la forma de hacerlo en otra parte_
_en este documento para la información_
_sobre la instalación, el cableado de energía,_
_y conexiones de Ethernet. El WinPLC se_
_debe reconocer en la red para proceder, y_
_use  Think & Do para establecer su_
_conexión al WinPLC._

<!-- page: 4 -->
Configurando el WinPLC como el “Runtime Target”

_Con el ProjectCenter de Think & Do Studio abierto, haga clic en la barra “Project_
_Explorer”, y se verá la información del proyecto en la ventana principal de ProjectCenter._
_En el área de “Runtime Target” area, seleccione “Windows CE - Think & Do WinPLC”_
_desde la lista que se despliega hacia abajo._

Barra Project Explorer Area de selección

Runtime Target

<!-- page: 5 -->
Usando ConnectivityCenter de Think & Do para configurar el módulo
H2-SERIO

_ConnectivityCenter es la herramienta de_
_Think & Do Studio para configurar los_
_aparatos de E/S. Vea la guía de aprendizaje_
_de Think & Do Studio (Capítulo 2) para_
_una información más detallada de como_
_usar ConnectivityCenter._

Haga clic aquí para abrir

ConnectivityCenter
desde el ProjectCenter

Menú de Driver s

_Abra el ConnectivityCenter._

_Esta figura muestras una pantalla_
_inicial de ConnectivityCenter sin_
_WinPLC conectado._

Agregando el Driver del
módulo H2-SERIO

_Nuevamente, vea la guía de_
_aprendizaje de Think & Do_
_Studio para más información_
_parta agregar drivers de E/S._

_Haga clic en el menú “Drivers”_
_y seleccione “Add”, o haga clic_
_en el botón de la barra de_
_herramientas Add Driver._

_Seleccione_ _“Think_ _&_ _Do_
_WinPLC_ _Backplane I/O” como_
_target o blanco._

<!-- page: 6 -->
Conectándose al WinPLC

_Para conectarse al WinPLC,_
_haga clic en “Configuration” y_
_seleccione “Connect”._

_Think & Do reconoce la base_
_DL205_ _cuando_ _se_ _haya_
_configurado. El WinPLC es_
_mostrado en la ranura de la_
_CPU, y se muestra el módulo_
_H2-SERIO donde usted lo ha_
_instalado._

_Haga clic en “Serial Driver”._

_Usted verá que un cuadro de_
_configuración de puerto para_
_cada_ _puerto_ _serial_ _que_
_reconoce Think & Do Studio ._
_En el ejemplo a la derecha,_
_Think_ _&_ _Do_ _ve_
_cuatro_ _puertos_
_seriales. Uno está_
_en el WinPLC y los_
_otros tres están en_
_el módulo serial de_
_E/S._

_Note que en Think_
_& Do los puertos se_
_enumeran COM 1 a_
_COM 4. COM 1 está_
_en el WinPLC. COM_
_2 a COM 4 están en_
_el primer módulo_
_serial de E/S en la_
_base. Think & Do_
_cuenta los puertos_
_seriales de arriba_
_para abajo (en el_
_módulo serial de_
_E/S) y de izquierda a derecha en relación a la posición de la ranura._

_Si usted instala módulos adicionales del módulo H2-SERIO más tarde, sepa que el_
_orden de los módulos en la base determina sus números de COM. Si usted instala_
_un módulo H2-SERIO entre un módulo H2-SERIO existente y la CPU, las_
_configuraciones del puerto seguirán siendo iguales, pero el número de COM_
_cambiará._

<!-- page: 7 -->
Configurando parámetros
de los puertos seriales

_Para configurar los parámetros_
_del puerto serial, haga clic en_
_“Serial Driver” en el área_
_izquierdo de la ventana de_
_ConnectivityCenter. Usted verá_
_un cuadro de configuración de_
_un puerto para cada puerto_
_serial que reconoceThink & Do._
_En el ejemplo a la derecha,_
_Think & Do sees four serial_
_ports. Uno está en el WinPLC y_
_los otros tres están en el_
_módulo H2-SERIO._

Ampliar el área de la
ventana

_Coloque el cursor en la línea_
_que separa la ventana superior_
_de la ventana más abajo._
_Mueva esta línea arrastrando la_
_línea con el puntero del_
_mouse._ _Haga_ _clic_ _en_ _la_
_lengüeta en la parte inferior de_
_la ventana marcada “Module_
_Info.” Usted verá una pantalla_
_que parezca similar a la que_
_está mostrada aquí. Los menús_
_le permiten cambiar pará-_
_metros del puerto serial._

Información del Módulo.

_Seleccione el puerto cuyos parámetros desea cambiar haciendo clic en ese puerto en el_
_área derecho superior. Realice los cambios en el área más bajo y salve los cambios_
_usando las teclas <_ **Ctrl + S>** _._
