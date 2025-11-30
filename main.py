class Auto:
    def __init__(self, modelo, color):
        self.modelo = modelo
        self.color = color
        self.encendido = False
        self.velocidad = 0

    def encender(self):
        if not self.encendido:
            self.encendido = True
            print("🚗 El auto está encendido.")
        else:
            print("⚠️ El auto ya estaba encendido.")

    def apagar(self):
        if self.encendido:
            self.encendido = False
            self.velocidad = 0
            print("🛑 El auto se ha apagado.")
        else:
            print("⚠️ El auto ya estaba apagado.")

    def acelerar(self, kmh):
        if self.encendido:
            self.velocidad += kmh
            print(f"➡️ Aceleraste {kmh} km/h. Velocidad actual: {self.velocidad} km/h")
        else:
            print("❌ No puedes acelerar con el auto apagado.")

    def desacelerar(self, kmh):
        if self.encendido:
            self.velocidad -= kmh
            if self.velocidad < 0:
                self.velocidad = 0
            print(f"⬅️ Desaceleraste {kmh} km/h. Velocidad actual: {self.velocidad} km/h")
        else:
            print("❌ No puedes desacelerar con el auto apagado.")

    def ver_estado(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print("\n📌 ESTADO DEL AUTO")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Estado: {estado}")
        print(f"Velocidad actual: {self.velocidad} km/h\n")


# ========== PROGRAMA PRINCIPAL ==========
auto = Auto("Toyota Supra", "Rojo")

while True:
    print("=== MENÚ DEL AUTO ===")
    print("1. Encender")
    print("2. Apagar")
    print("3. Acelerar")
    print("4. Desacelerar")
    print("5. Ver estado del auto")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        auto.encender()
    elif opcion == "2":
        auto.apagar()
    elif opcion == "3":
        km = int(input("¿Cuántos km/h quieres acelerar? "))
        auto.acelerar(km)
    elif opcion == "4":
        km = int(input("¿Cuántos km/h quieres desacelerar? "))
        auto.desacelerar(km)
    elif opcion == "5":
        auto.ver_estado()
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("❌ Opción no válida.\n")
