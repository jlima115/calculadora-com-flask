from flask import Flask, render_template, request 

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado_afim = None
    resultado_quad = None
    area_triangulo = None 
    area_quadrado = None 
    area_retangulo = None

    if request.method == "POST":

        if "calc_afim" in request.form:
            a = float(request.form["a"])
            b = float(request.form["b"])
            x = float(request.form["x"])
            resultado_afim = a * x + b

        if "calc_quad" in request.form:
            a2 = float(request.form["a2"])
            b2 = float(request.form["b2"])
            c2 = float(request.form["c2"])
            x2 = float(request.form["x2"])
            resultado_quad = a2 * (x2 ** 2) + b2 * x2 + c2 

        if "area_triangulo" in request.form:
            b = float(request.form["b"])
            h = float(request.form["h"])
            area_triangulo = (b*h)/2 

        if "area_quadrado" in request.form:
            l = float(request.form["l"])
            area_quadrado = l**2 

        if "area_retangulo" in request.form:
            b = float(request.form["b"])
            h = float(request.form["h"])
            area_retangulo= b*h

    return render_template(
        "index.html",
        resultado_afim=resultado_afim, 
        resultado_quad=resultado_quad,
        area_triangulo=area_triangulo,
        area_quadrado=area_quadrado,
        area_retangulo=area_retangulo
)

if __name__ == "__main__":
    app.run(debug=True)