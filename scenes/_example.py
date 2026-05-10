from pixelreel import Scene, Rect

scene = Scene(name="example", duration=2.0)
a = Rect(x=20, y=70, w=40, h=40, color="amber")
b = Rect(x=140, y=70, w=40, h=40, color="teal")
c = Rect(x=260, y=70, w=40, h=40, color="purple")
scene.add(a, b, c)
