from kivy.uix.popup import Popup
from kivy.uix.label import Label

class ModbusPopup(Popup):
    '''
    Popup da config MODBUS
    '''
    _info_lb = None
    
    def __init__(self, server_ip, server_port,**kwargs):
        '''
        Construtor da classe MODBUS
        '''        
        super().__init__(**kwargs)
        self.ids.txt_ip.text = str(server_ip)
        self.ids.txt_porta.text = str(server_port)
        
    def setInfo(self, message):
        self.ids.info_label.text = message

class ScanPopup(Popup):
    '''
    Popup da config scan time
    '''
    def __init__(self, scantime ,**kwargs):
        '''
        Construtor da classe ScanPopup
        '''
        super().__init__(**kwargs)
        self.ids.txt_st.text = str(scantime)

class MotorPopup(Popup):
    '''
    Popup da tela do motor
    '''
    pass