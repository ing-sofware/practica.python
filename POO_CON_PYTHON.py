class Persona:
    def __init__(self,nombre,altura,peso):
        self.nombre = nombre
        self.altura = altura
        self.peso = peso 
    def mostrar(self):
        print(f" hola {self.nombre} tu  altura  es {self.altura} y tu peso es {self.peso} ")
    def calcular_imc(self):
        imc = self.peso / (self.altura * self.altura)
        print(f"el resultado es {imc}")
        return imc
    def clasificar(self):
        imc = self.calcular_imc()
        if imc < 18.5:
            return "bajo peso"
        elif imc < 25:
            return "normal"
        else:
            return "sobre peso"

respuesta = "s"
personas = []
# el bucle seguira mediante la respuesta que ingresemos es (s) y no (n)
while respuesta == "s":
    
    
    nombre = input("ingrese su nombre :")
    print(f"hola {nombre}")
    try:
        peso = float(input("ingrese un peso :"))
        altura = float(input("ingrese su altura :"))
    except ValueError:
        print("escribe solo numeros")
        continue
    if 60 <= peso <= 90 and 1.50 <= altura <= 1.90:
        persona=Persona(nombre,altura,peso)
        personas.append(persona)
    else:
        print("debe de ingresar numeros en kg y metro ") 
    respuesta = input("seguir s/n?") 
    print(f"hay {len(personas)} persona  guardada ")

    # en cada vuelta muestra la funcion clasificar() con la persona que ingresemos
conteo = {}
for persona in personas:
            resultado = persona.clasificar() 
            print(f" {persona.nombre} peso  {persona.peso} -> {resultado} ")

            conteo[resultado]= conteo.get(resultado,0)+1
for categoria,valor in conteo.items():
    print(f"{categoria}: {valor}")
   
   
