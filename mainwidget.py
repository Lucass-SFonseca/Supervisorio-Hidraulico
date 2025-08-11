from kivy.uix.boxlayout import BoxLayout
from popups import ModbusPopup, MotorPopup, ScanPopup
from pyModbusTCP.client import ModbusClient
from kivy.core.window import Window
from threading import Thread
from time import sleep
import random
from datetime import datetime
from kivy.uix.widget import Widget

class MainWidget(BoxLayout):
    '''
    Widget principal
    '''
    _updateThread = None
    _updateWidgets = True
    _vol = 0
    _vol_t1 = 0
    _vol_t2 = 0
    _tags = {}
    
    def __init__(self, **kwargs):
        '''
        Construtor do widget principal
        '''
        super().__init__()
        self._scan_time = kwargs.get('scan_time')
        self._serverIP = kwargs.get('server_ip')
        self._serverPort = kwargs.get('server_port')
        self._modbusPopup = ModbusPopup(self._serverIP, self._serverPort)
        self._scanPopup = ScanPopup(self._scan_time)
        self._motorPopup = MotorPopup()
        self._modbusClient = ModbusClient (host=self._serverIP,port=self._serverPort)
        self._meas = {}
        self._meas['timestamp'] = None
        self._meas['values'] = {}
        for key, value in kwargs.get('modbus_addrs').items():
            plot_color = (random.random(),random.random(),random.random(),1)
            self._tags[key] = {'addr': value, 'color': plot_color}
        
    def startDataRead(self, ip, port):
        '''
        Método usado para configuração do IP e porta do servidor MODBUS
        e inicializar uma thread para leitura de dados e atualização da
        interface gráfica
        '''
        self._serverIP = ip
        self._serverPort = port
        self._modbusClient.host = "127.0.0.1"
        self._modbusClient.port = 502
        try:
            Window.set_system_cursor("wait")
            self._modbusClient.open()
            Window.set_system_cursor("arrow")
            
            if self._modbusClient.is_open:
                self.updateThread = Thread(target=self.updater)
                self.updateThread.start()
                self.ids.img_con.source = 'imgs/conectado.png'
                self._modbusPopup.setInfo("")
                self._modbusPopup.dismiss()
            else:
                self._modbusPopup.setInfo("Falha na conexão com o servidor")
        except Exception as e:
            print("Erro: ", e.args)
    
    def updater(self):
        '''
        Método que invoca as rotinas de leitura dos dados, atualização da
        interface e inserção dos dados no Banco de Dados
        '''
        try:
            while self._updateWidgets:
                self.readData()
                self.updateGUI()
                #inserir os dados no BD
                sleep(self._scan_time/1000)
        except Exception as e:
            self._modbusClient.close()
            print("Erro: ", e.args)
            
    def readData (self):
        '''
        Metodo p/ leitura dos dados
        '''
        self._meas['timestamp'] = datetime.now()
        for key,value in self._tags.items():
            self._meas['values'][key] = self._modbusClient.read_holding_registers(value['addr'],1)[0]
            
    def updateGUI(self):
        '''
        Atualiza dados na interface
        '''
        print("Atualizando GUI...")
        
        for value in self._tags.items():
            #self._vol = self._vol + self._meas['values']['vazao']*self._scan_time/(1/3600000)
            #self._vol_t1 = 100*self._vol/1000 #volume do tanque cheio'
            #self._vol_t2 = 100-self._vol_t1
            #self.ids.volume_tq1.text = str(self._vol_t1)
            #self.ids.volume_tq2.text = str(self._vol_t2)
            self.ids.volume_tq1.text = str(self._meas['values']['vazao']/2)
            self.ids.volume_tq2.text = str(100-(self._meas['values']['vazao']/2))
        
        for key,value in self._tags.items():
            if self.ids.get(key) != None:
                self.ids[key].text = str(self._meas['values'][key])
            elif self._motorPopup.ids.get(key) != None:
                self._motorPopup.ids[key].text = str(self._meas['values'][key])
        self.ids.lb_vazao.size = (self.ids.lb_vazao.size[0],(self._meas['values']['vazao']/120)*110)
        self.ids.lb_pressao.size = (self.ids.lb_pressao.size[0],(self._meas['values']['pressao']/120)*110)
        self.ids.lb_tq1.size = (self.ids.lb_tq1.size[0],((self._meas['values']['vazao']/2)/100)*110)
        self.ids.lb_tq2.size = (self.ids.lb_tq2.size[0],((100-(self._meas['values']['vazao']/2))/100)*110)
    
    def stopRefresh(self):
        self._updateWidgets = False
    
        
                
