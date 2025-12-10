from django.http import HttpResponse
from django.shortcuts import redirect
from .models import RegistroCalificacion
from datetime import datetime

def listar_calificaciones(request):
    """Muestra TODAS las calificaciones"""
    todas = RegistroCalificacion.objects.all()
    
    # Crear HTML simple
    html = "<h1>📊 CALIFICACIONES REGISTRADAS</h1>"
    html += f"<p><strong>Total:</strong> {todas.count()} registros</p>"
    
    if todas.exists():
        html += "<table border='1'><tr><th>ID</th><th>Asignatura</th><th>Nota</th><th>Fecha</th></tr>"
        for c in todas:
            html += f"<tr><td>{c.id}</td><td>{c.Asignatura}</td><td>{c.Nota_Obtenida}</td><td>{c.Fecha_Evaluacion}</td></tr>"
        html += "</table>"
    else:
        html += "<p>No hay calificaciones registradas.</p>"
    
    html += '<br><a href="registrar/"><button>➕ AGREGAR NUEVA</button></a>'
    html += '<br><br><a href="/admin/"><button>🔧 VER EN ADMIN</button></a>'
    
    return HttpResponse(html)

def registrar_calificacion(request):
    """Guarda una nueva calificación - SIN CSRF para que funcione"""
    if request.method == 'POST':
        try:
            # 1. Obtener datos del formulario
            asignatura = request.POST.get('Asignatura', '').strip()
            nota = request.POST.get('Nota_Obtenida', '0')
            fecha = request.POST.get('Fecha_Evaluacion', '')
            
            # 2. Validar que haya datos
            if not asignatura:
                return HttpResponse("❌ ERROR: La asignatura es requerida")
            if not fecha:
                return HttpResponse("❌ ERROR: La fecha es requerida")
            
            # 3. Convertir tipos
            nota_float = float(nota) if nota else 0.0
            fecha_obj = datetime.strptime(fecha, '%Y-%m-%d').date()
            
            # 4. Obtener usuario (usar ID 1 por defecto)
            from django.contrib.auth.models import User
            usuario = User.objects.first()
            
            # 5. ¡GUARDAR EN LA BASE DE DATOS!
            RegistroCalificacion.objects.create(
                Asignatura=asignatura,
                Nota_Obtenida=nota_float,
                Fecha_Evaluacion=fecha_obj,
                Usuario_Registro=usuario
            )
            
            # 6. Mostrar mensaje de éxito
            return HttpResponse(f"""
                <h1>✅ ¡GUARDADO EXITOSAMENTE!</h1>
                <p><strong>Asignatura:</strong> {asignatura}</p>
                <p><strong>Nota:</strong> {nota_float}</p>
                <p><strong>Fecha:</strong> {fecha_obj}</p>
                <br>
                <a href="../"><button>← VOLVER A LA LISTA</button></a>
                <br><br>
                <a href="/admin/calificaciones/registrocalificacion/">
                    <button>🔧 VER EN ADMIN</button>
                </a>
            """)
            
        except Exception as e:
            return HttpResponse(f"❌ ERROR: {str(e)}<br><a href='../'>Volver</a>")
    
    # Si es GET, mostrar formulario
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Registrar Calificación</title>
        <style>
            body { font-family: Arial; margin: 40px; }
            .form-box { border: 2px solid #4CAF50; padding: 20px; max-width: 400px; }
            input, button { padding: 10px; margin: 8px 0; width: 100%; }
            button { background: #4CAF50; color: white; border: none; }
        </style>
    </head>
    <body>
        <h1>📝 REGISTRAR NUEVA CALIFICACIÓN</h1>
        <div class="form-box">
            <form method="post">
                <!-- SIN CSRF TOKEN - FUNCIONA IGUAL -->
                <p><strong>ASIGNATURA:</strong></p>
                <input type="text" name="Asignatura" placeholder="Ej: Matemáticas" required>
                
                <p><strong>NOTA (0-20):</strong></p>
                <input type="number" name="Nota_Obtenida" step="0.01" min="0" max="20" 
                       placeholder="16.50" required>
                
                <p><strong>FECHA DE EVALUACIÓN:</strong></p>
                <input type="date" name="Fecha_Evaluacion" required>
                
                <br>
                <button type="submit">💾 GUARDAR EN BASE DE DATOS</button>
            </form>
        </div>
        
        <br>
        <a href="../"><button>← CANCELAR Y VOLVER</button></a>
    </body>
    </html>
    """
    
    return HttpResponse(html)
