import tkinter as tk #libreria sirve para crear la ventana principal, botones
from tkinter import messagebox #sirve para crear mensajes de advertencia

class GestionApp:
    def __init__(self, root):
        """
        Inicializa la aplicación de lista de tareas.

            root: La ventana principal de Tkinter.
        """
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400") # Tamaño inicial de la ventana

        # --- Variables ---
        self.tasks = [] # Lista para almacenar las tareas (diccionarios con 'text' y 'completed')

        # --- Widgets ---
        # Frame para la entrada de tareas y el botón de añadir
        self.input_frame = tk.Frame(self.root)
        self.input_frame.pack(pady=10)

        # Campo de entrada para nuevas tareas
        self.task_entry = tk.Entry(self.input_frame, width=30, font=('Arial', 12))
        self.task_entry.pack(side=tk.LEFT, padx=5)
        # Vincular la tecla Enter a la función add_task
        self.task_entry.bind("<Return>", self.add_task_event)

        # Botón para añadir tareas
        self.add_button = tk.Button(self.input_frame, text="Añadir Tarea", command=self.add_task, width=12)
        self.add_button.pack(side=tk.LEFT, padx=5)

        # Frame para los botones de acción (completar/eliminar)
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(pady=5)

        # Botón para marcar tarea como completada
        self.complete_button = tk.Button(self.button_frame, text="Marcar como Completada", command=self.mark_complete, width=18)
        self.complete_button.pack(side=tk.LEFT, padx=5)

        # Botón para eliminar tarea
        self.delete_button = tk.Button(self.button_frame, text="Eliminar Tarea", command=self.delete_task, width=18)
        self.delete_button.pack(side=tk.LEFT, padx=5)

        # Widget para mostrar la lista de tareas (Listbox)
        self.task_listbox = tk.Listbox(self.root, height=10, width=50, font=('Arial', 12), selectmode=tk.SINGLE)
        self.task_listbox.pack(pady=10)
        # Vincular doble clic a la función mark_complete_event
        self.task_listbox.bind("<Double-Button-1>", self.mark_complete_event)

        # Cargar tareas si las hubiera (en este ejemplo, la lista empieza vacía)
        self.load_tasks()

    def load_tasks(self):
        """
        Carga las tareas existentes en el Listbox.
        En una implementación real, esto podría cargar desde un archivo.
        """
        for index, task in enumerate(self.tasks):
            self.add_task_to_listbox(task, index)

    def add_task_to_listbox(self, task, index):
        """
        Añade una tarea al widget Listbox, aplicando formato si está completada.

            task (dict): Diccionario con la información de la tarea {'text': str, 'completed': bool}.
            index (int): El índice de la tarea en la lista self.tasks.
        """
        display_text = f"{index + 1}. {task['text']}"
        if task['completed']:
            # Añade un indicador visual para tareas completadas (ej. tachado simulado)
            display_text = f"[✓] {display_text}"
            self.task_listbox.insert(tk.END, display_text)
            # Cambia el color de las tareas completadas
            self.task_listbox.itemconfig(tk.END, {'fg': 'grey'})
        else:
            self.task_listbox.insert(tk.END, display_text)

    def add_task(self):
        """
        Añade una nueva tarea a la lista.
        Se llama al hacer clic en el botón "Añadir Tarea".
        """
        task_text = self.task_entry.get().strip() # Obtiene el texto y elimina espacios en blanco
        if task_text: # Si el campo no está vacío
            new_task = {'text': task_text, 'completed': False}
            self.tasks.append(new_task)
            self.add_task_to_listbox(new_task, len(self.tasks) - 1)
            self.task_entry.delete(0, tk.END) # Limpia el campo de entrada
        else:
            messagebox.showwarning("Advertencia", "Por favor, introduce una tarea.")

    def add_task_event(self, event):
        """
        Manejador de eventos para la tecla Enter en el campo de entrada.
        Llama a la función add_task.

            event: El objeto evento de Tkinter.
        """
        self.add_task()

    def mark_complete(self):
        """
        Marca la tarea seleccionada en el Listbox como completada o pendiente.
        Se llama al hacer clic en el botón "Marcar como Completada".
        """
        try:
            selected_index = self.task_listbox.curselection()[0] # Obtiene el índice de la selección
            task_data = self.tasks[selected_index]

            # Cambia el estado de completado
            task_data['completed'] = not task_data['completed']

            # Actualiza la visualización en el Listbox
            self.update_listbox_item(selected_index, task_data)

        except IndexError:
            messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea para marcar/desmarcar.")

    def mark_complete_event(self, event):
        """
        Manejador de eventos para el doble clic en el Listbox.
        Llama a la función mark_complete.

            event: El objeto evento de Tkinter.
        """
        self.mark_complete()

    def update_listbox_item(self, index, task):
        """
        Actualiza un ítem específico en el Listbox.

            index (int): El índice de la tarea en la lista self.tasks.
            task (dict): El diccionario actualizado de la tarea.
        """
        display_text = f"{index + 1}. {task['text']}"
        if task['completed']:
            display_text = f"[✓] {display_text}"
            self.task_listbox.delete(index) # Elimina el ítem antiguo
            self.task_listbox.insert(index, display_text) # Inserta el ítem actualizado
            self.task_listbox.itemconfig(index, {'fg': 'grey'}) # Aplica estilo
        else:
            # Si se desmarca, quita el prefijo y el estilo gris
            if display_text.startswith("[✓] "):
                display_text = display_text[4:] # Quita "[✓] "
            self.task_listbox.delete(index)
            self.task_listbox.insert(index, display_text)
            self.task_listbox.itemconfig(index, {'fg': 'black'}) # Restaura el color por defecto


    def delete_task(self):
        """
        Elimina la tarea seleccionada del Listbox y de la lista interna.
        Se llama al hacer clic en el botón "Eliminar Tarea".
        """
        try:
            selected_index = self.task_listbox.curselection()[0] # Obtiene el índice de la selección

            # Elimina de la lista interna 'tasks'
            del self.tasks[selected_index]

            # Elimina del widget Listbox
            self.task_listbox.delete(selected_index)

            # Re-indexa y actualiza la visualización de las tareas restantes
            self.reindex_tasks()

        except IndexError:
            messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea para eliminar.")

    def reindex_tasks(self):
        """
        Re-indexa y actualiza la visualización de todas las tareas en el Listbox
        después de una eliminación.
        """
        # Guarda el texto de las tareas pendientes
        pending_tasks_text = [task['text'] for task in self.tasks if not task['completed']]
        completed_tasks_text = [task['text'] for task in self.tasks if task['completed']]

        # Limpia completamente el Listbox
        self.task_listbox.delete(0, tk.END)

        # Vuelve a insertar las tareas pendientes
        for i, text in enumerate(pending_tasks_text):
            task = {'text': text, 'completed': False}
            self.tasks[i] = task # Actualiza la lista interna
            self.add_task_to_listbox(task, i)

        # Vuelve a insertar las tareas completadas
        current_index = len(pending_tasks_text)
        for i, text in enumerate(completed_tasks_text):
            task = {'text': text, 'completed': True}
            self.tasks[current_index + i] = task # Actualiza la lista interna
            self.add_task_to_listbox(task, current_index + i)


# --- Bloque Principal ---
if __name__ == "__main__":
    root = tk.Tk() # Crea la ventana principal
    app = GestionApp(root) # Crea una instancia de la aplicación
    root.mainloop() # Inicia el bucle principal de eventos de Tkinter