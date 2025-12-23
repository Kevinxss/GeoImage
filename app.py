import customtkinter as ctk
import numpy as np
from PIL import Image, ImageTk
from tkinter import filedialog 

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue") 

class ImageProcessorTemplate(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Template Visualización PDI")
        self.geometry("1000x700")
        
        # Variables 
        self.original_image_np = np.zeros((400, 400, 3), dtype=np.uint8) 
        self.processed_image_np = np.zeros((400, 400, 3), dtype=np.uint8)
        
        # Configurar la Rejilla //Grid
        self.grid_columnconfigure(0, weight=1)       # Panel de Controles
        self.grid_columnconfigure((1, 2), weight=3)  # Visualización
        self.grid_rowconfigure(0, weight=1)

        self.create_widgets()
        
        # Mostrar la imagen negra inicial para llenar los labels
        self.update_image_display(self.original_image_np, self.original_label)
        self.update_image_display(self.processed_image_np, self.processed_label)
        

    # --- 1. Utilidades de Conversión y Visualización ---
    def convert_np_to_ctk(self, np_image, max_size=(450, 450)):
        
        try:
            img_pil = Image.fromarray(np_image, mode="RGB")
        except ValueError:
            # Manejo de arrays con dimensiones incorrectas (ej: 2D)
            img_pil = Image.fromarray(np.stack([np_image]*3, axis=2), mode="RGB") 

        img_pil.thumbnail(max_size) 
        return ImageTk.PhotoImage(img_pil)

    def update_image_display(self, np_array, label_widget):
        
        
        # Convertir a formato CTk (
        ctk_image = self.convert_np_to_ctk(np_array)
        
        # Actualizar el Label
        label_widget.configure(image=ctk_image, text="")
        label_widget.image = ctk_image # Mantener la referencia para evitar que se borre

    # WIDGETS
    def create_widgets(self):
        
        #  Panel de Controles 
        control_frame = ctk.CTkFrame(self)
        control_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        control_frame.grid_columnconfigure(0, weight=1)
        
        # Título
        ctk.CTkLabel(control_frame, text="CONTROL DE IMAGEN", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, padx=10, pady=(20, 10))

        # Botón para Cargar Imagen
        self.load_button = ctk.CTkButton(control_frame, text="Cargar Nueva Imagen", command=self.open_image_dialog)
        self.load_button.grid(row=1, column=0, padx=20, pady=10)
        
        # Etiqueta de la Función
        ctk.CTkLabel(control_frame, text="Función a Aplicar (p. ej., R*2)").grid(row=2, column=0, padx=10, pady=(20, 0))
        
        # Campo de Entrada para la Función
        self.function_entry = ctk.CTkEntry(control_frame, placeholder_text="F(R, G, B, x, y)...")
        self.function_entry.grid(row=3, column=0, padx=20, pady=(0, 20), sticky="ew")

        # Botón Aplicar 
        self.apply_button = ctk.CTkButton(control_frame, text="Aplicar Transformación", command=self.placeholder_transformation)
        self.apply_button.grid(row=4, column=0, padx=20, pady=10)

        # Área de Visualización (Columnas 1 y 2)
        
        # Label para la imagen original
        ctk.CTkLabel(self, text="IMAGEN ORIGINAL", font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=1, padx=(50, 10), pady=(20, 0), sticky="n")
        self.original_label = ctk.CTkLabel(self, text="Cargando...")
        self.original_label.grid(row=0, column=1, padx=(50, 10), pady=(50, 20), sticky="n")

        # Label para la imagen procesada
        ctk.CTkLabel(self, text="IMAGEN PROCESADA", font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=2, padx=(10, 50), pady=(20, 0), sticky="n")
        self.processed_label = ctk.CTkLabel(self, text="Esperando función...")
        self.processed_label.grid(row=0, column=2, padx=(10, 50), pady=(50, 20), sticky="n")

    # --- 3. Lógica de Archivos y Placeholders ---
    def open_image_dialog(self):
        """Abre un diálogo de archivos para que el usuario seleccione una imagen."""
        filepath = filedialog.askopenfilename(
            title="Seleccionar Archivo de Imagen",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")]
        )
        if filepath:
            print(f"Archivo seleccionado: {filepath}")
            try:
                # Cargar con PIL y asegurar formato RGB
                img_pil = Image.open(filepath).convert("RGB")
                self.original_image_np = np.asarray(img_pil, dtype=np.uint8)
                
                # Actualizar ambas ventanas (Original y Procesada)
                self.update_image_display(self.original_image_np, self.original_label)
                # Opcional: Limpiar el área de procesado
                self.processed_image_np = self.original_image_np.copy()
                self.update_image_display(self.processed_image_np, self.processed_label)
                
            except Exception as e:
                print(f"Error al cargar o procesar el archivo: {e}")
                
    def placeholder_transformation(self):
        """Función placeholder."""
        function_text = self.function_entry.get()
        print(f"--- Función recibida: {function_text} ---")
        
        # --- Punto de Integración Clave ---

        # reemplazar esta línea
        new_processed_np = self.original_image_np.copy() 
        
        # Ejemplo de prueba 
        if not function_text:
             new_processed_np = 255 - self.original_image_np 
             
        self.processed_image_np = new_processed_np
        self.update_image_display(self.processed_image_np, self.processed_label)


# --- INICIO DE LA APLICACIÓN ---
if __name__ == "__main__":
    app = ImageProcessorTemplate()
    app.mainloop()