from kivy.app import App
from mainwidget import MainWidget
from kivy.lang.builder import Builder

class MainApp(App):

    def build(self):
        '''
        Método que gera o app com a widget principal
        '''
        self._widget = MainWidget(scan_time=1000, server_ip='127.0.0.1', server_port=502,
        modbus_addrs = {
            'rot_motor': 1000,
            'torque_motor': 1004,
            'pressao': 1002,
            'vazao': 1003,
            'temp_enrolamento_R_motor': 1004,
            'temp_enrolamento_S_motor': 1005,
            'temp_enrolamento_T_motor': 1006,
            'temperatura_carcaca': 1007,
            'corrente_R': 1000,
            'corrente_S': 1001,
            'corrente_T': 1002,
            'corrente_media': 1003,
            'tensao_RS': 1004,
            'tensao_ST': 1005,
            'tensao_TR': 1006,
            'potencia_aparente_total': 1007,
            'potencia_aparente_r': 1000,
            'potencia_aparente_s': 1001,
            'potencia_aparente_t': 1002,
            'potencia_reativa_total': 1003,
            'potencia_reativa_r': 1004,
            'potencia_reativa_s': 1005,
            'potencia_reativa_t': 1006,
            'potencia_ativa_total': 1007,
            'potencia_ativa_r': 1000,
            'potencia_ativa_s': 1001,  
            'potencia_ativa_t': 1002
        }                                                   
        )
        return self._widget
    def on_stop(self):
        self._widget.stopRefresh()
    
if __name__ == "__main__":
    Builder.load_string(open('mainwidget.kv', encoding='utf-8').read(), rulesonly=True)
    Builder.load_string(open('popups.kv', encoding='utf-8').read(), rulesonly=True)
    MainApp().run()
    