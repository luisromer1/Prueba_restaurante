class Empleado:
    def __init__(self, id, nombre, cargo):
        self.id = id
        self.nombre = nombre
        self.cargo = cargo

class Turno:
    def __init__(self, id, id_empleado, fecha_inicio, fecha_fin):
        self.id = id
        self.id_empleado = id_empleado
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin

class ServicioTurno:
    """Servicio encargado de asignar turnos y consultas"""
    def __init__(self):
        self.empleados = []
        self.turnos = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        print(f"Empleado agregado: {empleado.nombre}, Cargo: {empleado.cargo}")

    def asignar_turno(self, id_empleado, fecha_inicio, fecha_fin):
        empleado = next((e for e in self.empleados if e.id == id_empleado), None)
        if not empleado:
            print("Empleado no encontrado.")
            return None
        nuevo_turno = Turno(len(self.turnos)+1, id_empleado, fecha_inicio, fecha_fin)
        self.turnos.append(nuevo_turno)
        print(f"Turno asignado a {empleado.nombre} desde {fecha_inicio} hasta {fecha_fin}")
        return nuevo_turno

    def listar_empleados_con_turnos(self):
        print("\n--- LISTA DE EMPLEADOS CON TURNOS ---")
        for e in self.empleados:
            emp_turnos = [t for t in self.turnos if t.id_empleado == e.id]
            print(f"Empleado: {e.nombre}, Cargo: {e.cargo}, Cantidad de turnos: {len(emp_turnos)}")
            for t in emp_turnos:
                print(f"  Turno {t.id}: {t.fecha_inicio} - {t.fecha_fin}")

    def buscar_empleado_con_turnos(self, id_empleado):
        empleado = next((e for e in self.empleados if e.id == id_empleado), None)
        if not empleado:
            print("Empleado no encontrado.")
            return
        emp_turnos = [t for t in self.turnos if t.id_empleado == id_empleado]
        print(f"\nEmpleado: {empleado.nombre}, Cargo: {empleado.cargo}")
        if emp_turnos:
            for t in emp_turnos:
                print(f"  Turno {t.id}: {t.fecha_inicio} - {t.fecha_fin}")
        else:
            print("  No tiene turnos asignados.")


# EJEMPLO DE USO
# ----------------------
servicio = ServicioTurno()

# a) Crear empleados
empleado1 = Empleado(1, "Luis Romero", "Cocinero")
empleado2 = Empleado(2, "Pedro Tejerina", "Mesero")
servicio.agregar_empleado(empleado1)
servicio.agregar_empleado(empleado2)

# b) Asignar turnos
servicio.asignar_turno(1, "2025-11-20 08:00", "2025-11-20 16:00")
servicio.asignar_turno(2, "2025-11-20 16:00", "2025-11-20 00:00")

# c) Listar empleados con turnos
servicio.listar_empleados_con_turnos()

# d) Buscar un empleado y mostrar sus turnos
servicio.buscar_empleado_con_turnos(1)
servicio.buscar_empleado_con_turnos(2)
