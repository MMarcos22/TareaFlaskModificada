const API_URL = "http://127.0.0.1:5000/estudiantes";

async function cargarEstudiantes() {
    const res = await fetch(API_URL);
    const data = await res.json();
    const tabla = document.getElementById("tabla-estudiantes");
    tabla.innerHTML = "";
    data.forEach(e => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${e.ID}</td>
            <td>${e.Nombre}</td>
            <td>${e.Apellidos}</td>
            <td>${e.Edad}</td>
            <td>${e.Carrera}</td>
            <td>${e.Universidad}</td>
            <td class="actions">
                <button class="editar" onclick="editarEstudiante(${e.ID})">Editar</button>
                <button class="eliminar" onclick="eliminarEstudiante(${e.ID})">Eliminar</button>
            </td>
        `;
        tabla.appendChild(tr);
    });
}

document.getElementById("form-estudiante").addEventListener("submit", async e => {
    e.preventDefault();

    const idEdit = document.getElementById("edit-id").value;
    const edadValor = document.getElementById("edad").value.trim();
    const edadNumero = parseInt(edadValor, 10);

    if (isNaN(edadNumero)) {
        alert("Por favor ingresa una edad válida.");
        return;
    }

    const payload = {
        Nombre: document.getElementById("nombre").value.trim(),
        Apellidos: document.getElementById("apellidos").value.trim(),
        Edad: edadNumero,
        Carrera: document.getElementById("carrera").value.trim(),
        Universidad: document.getElementById("universidad").value.trim()
    };

    let res;
    if (idEdit) {
        // Modo edición → PUT
        res = await fetch(`${API_URL}/${idEdit}`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        document.getElementById("submit-btn").textContent = "Agregar";
        document.getElementById("submit-btn").classList.remove("guardar");
        document.getElementById("submit-btn").classList.add("agregar");
        document.getElementById("edit-id").value = "";
    } else {
        // Modo agregar → POST
        res = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
    }

    if (!res.ok) {
        const errorText = await res.text();
        alert("Error al guardar en la base de datos: " + errorText);
        return;
    }

    e.target.reset();
    cargarEstudiantes();
});

async function eliminarEstudiante(id) {
    if (!confirm('¿Eliminar este estudiante?')) return;
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    cargarEstudiantes();
}

async function editarEstudiante(id) {
    const res = await fetch(`${API_URL}/${id}`);
    const data = await res.json();
    document.getElementById("nombre").value = data.Nombre;
    document.getElementById("apellidos").value = data.Apellidos;
    document.getElementById("edad").value = data.Edad;
    document.getElementById("carrera").value = data.Carrera;
    document.getElementById("universidad").value = data.Universidad;
    document.getElementById("edit-id").value = data.ID;
    
    // Cambiar botón a modo guardar (amarillo)
    const btn = document.getElementById("submit-btn");
    btn.textContent = "Guardar";
    btn.classList.remove("agregar");
    btn.classList.add("guardar");

    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Inicializar
cargarEstudiantes();
