from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# EJERCICIO 1 (Pinturas)
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        precio_tarro = 9000
        total_sin = cantidad * precio_tarro
        
        # Porcentaje de descuento por la edad
        descuento_p = 0
        if 18 <= edad <= 30:
            descuento_p = 0.15
        elif edad > 30:
            descuento_p = 0.25
            
        # Cálculo de montos
        monto_desc = total_sin * descuento_p
        total_con = total_sin - monto_desc
        
        return render_template('ejercicio1.html', nombre=nombre, total_sin=total_sin, monto_desc=monto_desc, total_con=total_con)
    return render_template('ejercicio1.html')

# EJERCICIO 2 (usuarios)
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    # Base de datos local
    usuarios = {"juan": "admin", "pepe": "user"}
    
    if request.method == 'POST':
        user = request.form['usuario']
        pw = request.form['contrasena']
        
        # Verificación de los usuarios
        if user in usuarios and usuarios[user] == pw:
            if user == "juan":
                mensaje = f"Bienvenido administrador {user}"
            else:
                mensaje = f"Bienvenido usuario {user}"
        else:
            mensaje = "Usuario o contraseña incorrectos"
            
    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)