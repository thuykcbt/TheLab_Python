from kivy.app import App
from kivy.properties import StringProperty, BooleanProperty
from kivy.uix import widget
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.stacklayout import StackLayout
from kivy.uix.widget import Widget


class WidgetButton(GridLayout):
    my_text = StringProperty("1")
    my_text_input = StringProperty("Thuy")
    count =1
    count_enabled = BooleanProperty(True)
    #my_value = StringProperty("50")
    def __init__(self, **kwargs):
        super(WidgetButton, self).__init__(**kwargs)
    def on_button_click(self) :
        self.count += 1
        self.my_text = str(self.count)
    def toggle_button(self,widget   ) :
        print ("Toggle State" +widget.state)
        if widget.state == "normal":
            #OFF
            widget.text = "OFF"
            self.count_enabled = True
        else:
            #ON
            widget.text = "ON"
            self.count_enabled = False
    def switch_button(self,widget ) :
        if widget.active == True:
            print("Switch to ON")
        else:
            print("Switch to OFF")

    #def slider_on_value(self,widget ) :
    #    print("Slider On Value"+str(int(widget.value)))
    #    self.my_value = str(int(widget.value))
    def Text_Input_vali(self ,widget ) :
        self.my_text_input = "My Name is "+widget.text

class ScrollViewExample(ScrollView):
    pass



class StackLayoutExample(StackLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        for i in range(0,100):
            size = "100dp"
            b1 = Button(text=str(i+1),size_hint=(None,None),size =("100dp","100dp"))
            self.add_widget(b1)
#class GridLayoutExample(GridLayout):
 #   pass
#class AnchorLayoutExample(AnchorLayout):
 #   pass

class BoxLayoutExample(BoxLayout):
 """"  def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        b1 =    Button(text="A")
        b2 = Button(text="B")
        b3 = Button(text="C")
        self.add_widget(b1)
        self.add_widget(b3)
        self.add_widget(b2)
"""
 pass



class MainWidget(Widget):
    pass

class CanvasExample1(Widget):
    pass


class TheLabApp(App):
    pass
TheLabApp().run()