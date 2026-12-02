import shapelib
import turtle

def main():

    shapelib.similing_face(a:=int(input("Gulen yuz icin x koordinati: ")),b:=int(input("Gulen yuz icin y koordinati: ")))
    shapelib.draw_face_with_glasses(a:=int(input("Gozluklu yuz icin x koordinati: ")),b:=int(input("Gozluklu yuz icin y koordinati: ")))
    shapelib.suprised_face(a:=int(input("Sasirmis yuz icin x koordinati: ")),b:=int(input("Sasirmis yuz icin y koordinati: ")))
    shapelib.similing_with_tears(a:=int(input("Cok gulen yuz icin x koordinati: ")),b:=int(input("Cok gulen yuz icin y koordinati: ")))
    turtle.done()
    


main()