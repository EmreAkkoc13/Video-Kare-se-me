import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import cv2
import os
from pathlib import Path
import threading

class VideoFrameExtractor:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Video Kare Çıkarıcı")
        self.root.geometry("650x480")
        self.root.configure(bg='#1e1e2e')
        self.root.resizable(True, True)
        self.root.minsize(600, 400)
        
        # Modern stil tanımlamaları
        self.setup_styles()
        
        # Scroll container
        container = tk.Frame(root, bg='#1e1e2e')
        container.pack(fill=tk.BOTH, expand=True)
        
        # Canvas ve scrollbar
        self.canvas = tk.Canvas(container, bg='#1e1e2e', highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg='#1e1e2e')
        
        # Scroll bölgesini güncelle
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        # Canvas'a frame'i ekle
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack işlemleri
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Canvas boyut ayarlama
        def on_canvas_configure(event):
            # Canvas genişliğini scrollable_frame'e uygula
            self.canvas.itemconfig(self.canvas_window, width=event.width)
        
        self.canvas.bind('<Configure>', on_canvas_configure)
        
        # Mouse wheel scroll
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Ana container
        main_container = tk.Frame(self.scrollable_frame, bg='#1e1e2e')
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Başlık bölümü - Kompakt
        header_frame = tk.Frame(main_container, bg='#1e1e2e')
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Ana başlık
        title_label = tk.Label(header_frame, 
                              text="🎬 Video Kare Çıkarıcı", 
                              font=('Segoe UI', 18, 'bold'),
                              fg='#cdd6f4',
                              bg='#1e1e2e')
        title_label.pack()
        
        # Alt başlık
        subtitle_label = tk.Label(header_frame, 
                                 text="Videolarınızdan kolayca kare çıkarın", 
                                 font=('Segoe UI', 10),
                                 fg='#a6adc8',
                                 bg='#1e1e2e')
        subtitle_label.pack(pady=(3, 0))
        
        # Video seçme bölümü
        video_section = self.create_section(main_container, "📁 Video Dosyası")
        
        video_input_frame = tk.Frame(video_section, bg='#313244')
        video_input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.video_path_var = tk.StringVar()
        video_entry = tk.Entry(video_input_frame, 
                              textvariable=self.video_path_var,
                              font=('Segoe UI', 10),
                              bg='#45475a',
                              fg='#cdd6f4',
                              insertbackground='#cdd6f4',
                              relief='flat',
                              bd=0)
        video_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10), pady=8, ipady=8)
        
        video_btn = tk.Button(video_input_frame, 
                             text="📂 Seç",
                             command=self.select_video,
                             font=('Segoe UI', 10, 'bold'),
                             bg='#89b4fa',
                             fg='#1e1e2e',
                             relief='flat',
                             bd=0,
                             padx=20,
                             pady=8,
                             cursor='hand2')
        video_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=8)
        self.add_hover_effect(video_btn, '#74c7ec', '#89b4fa')
        
        # Çıktı klasörü bölümü
        output_section = self.create_section(main_container, "💾 Çıktı Klasörü")
        
        output_input_frame = tk.Frame(output_section, bg='#313244')
        output_input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.output_path_var = tk.StringVar(value="images")
        output_entry = tk.Entry(output_input_frame, 
                               textvariable=self.output_path_var,
                               font=('Segoe UI', 10),
                               bg='#45475a',
                               fg='#cdd6f4',
                               insertbackground='#cdd6f4',
                               relief='flat',
                               bd=0)
        output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10), pady=8, ipady=8)
        
        output_btn = tk.Button(output_input_frame, 
                              text="📁 Seç",
                              command=self.select_output,
                              font=('Segoe UI', 10, 'bold'),
                              bg='#a6e3a1',
                              fg='#1e1e2e',
                              relief='flat',
                              bd=0,
                              padx=20,
                              pady=8,
                              cursor='hand2')
        output_btn.pack(side=tk.RIGHT, padx=(0, 10), pady=8)
        self.add_hover_effect(output_btn, '#94d3a2', '#a6e3a1')
        
        # Ayarlar bölümü
        settings_section = self.create_section(main_container, "⚙️ Kare Alma Ayarları")
        
        settings_content = tk.Frame(settings_section, bg='#313244')
        settings_content.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Aralık ayarı
        interval_frame = tk.Frame(settings_content, bg='#313244')
        interval_frame.pack(fill=tk.X, pady=(10, 15))
        
        tk.Label(interval_frame, 
                text="⏱️ Kare alma aralığı:",
                font=('Segoe UI', 11, 'bold'),
                fg='#f9e2af',
                bg='#313244').pack(side=tk.LEFT, padx=(10, 15))
        
        self.interval_var = tk.StringVar(value="0.5")
        interval_combo = ttk.Combobox(interval_frame, 
                                     textvariable=self.interval_var, 
                                     width=8, 
                                     state="readonly",
                                     font=('Segoe UI', 10))
        interval_combo['values'] = ('0.1', '0.2', '0.25', '0.33', '0.5', '0.75', '1', '1.5', '2', '3', '5', '10', '15', '30', '60')
        interval_combo.pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Label(interval_frame, 
                text="saniye",
                font=('Segoe UI', 10),
                fg='#a6adc8',
                bg='#313244').pack(side=tk.LEFT)
        
        # Kalite ayarı
        quality_frame = tk.Frame(settings_content, bg='#313244')
        quality_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(quality_frame, 
                text="🎨 Görüntü kalitesi:",
                font=('Segoe UI', 11, 'bold'),
                fg='#f38ba8',
                bg='#313244').pack(side=tk.LEFT, padx=(10, 15))
        
        self.quality_var = tk.StringVar(value="90")
        quality_combo = ttk.Combobox(quality_frame, 
                                    textvariable=self.quality_var, 
                                    width=8, 
                                    state="readonly",
                                    font=('Segoe UI', 10))
        quality_combo['values'] = ('60', '70', '80', '90', '95', '100')
        quality_combo.pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Label(quality_frame, 
                text="%",
                font=('Segoe UI', 10),
                fg='#a6adc8',
                bg='#313244').pack(side=tk.LEFT)
        
        # İşlem butonu - Kompakt ve belirgin
        button_frame = tk.Frame(main_container, bg='#1e1e2e')
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        self.process_btn = tk.Button(button_frame, 
                                    text="🚀 KARELERI ÇIKAR",
                                    command=self.start_extraction,
                                    font=('Segoe UI', 14, 'bold'),
                                    bg='#f38ba8',
                                    fg='#ffffff',
                                    relief='flat',
                                    bd=0,
                                    padx=30,
                                    pady=12,
                                    cursor='hand2')
        self.process_btn.pack(pady=10)
        self.add_hover_effect(self.process_btn, '#f2d5cf', '#f38ba8')
        
        # İlerleme bölümü
        progress_section = self.create_section(main_container, "📊 İlerleme Durumu", show_initially=True)
        
        progress_content = tk.Frame(progress_section, bg='#313244')
        progress_content.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # İlerleme çubuğu
        progress_frame = tk.Frame(progress_content, bg='#313244')
        progress_frame.pack(fill=tk.X, pady=(10, 15))
        
        tk.Label(progress_frame, 
                text="📈 İlerleme:",
                font=('Segoe UI', 11, 'bold'),
                fg='#89dceb',
                bg='#313244').pack(anchor=tk.W, padx=(10, 0), pady=(0, 5))
        
        progress_bar_frame = tk.Frame(progress_frame, bg='#45475a', relief='flat', bd=1)
        progress_bar_frame.pack(fill=tk.X, padx=(10, 10), pady=(0, 10))
        
        self.progress = ttk.Progressbar(progress_bar_frame, mode='determinate', style='Custom.Horizontal.TProgressbar')
        self.progress.pack(fill=tk.X, padx=2, pady=2)
        
        # Durum etiketi
        self.status_label = tk.Label(progress_content, 
                                    text="🎯 Video seçin ve işlemi başlatın",
                                    font=('Segoe UI', 10),
                                    fg='#a6adc8',
                                    bg='#313244',
                                    wraplength=600)
        self.status_label.pack(padx=(10, 10), pady=(0, 10))
        
        # Sonuç etiketi
        self.result_label = tk.Label(progress_content, 
                                    text="",
                                    font=('Segoe UI', 11, 'bold'),
                                    fg='#a6e3a1',
                                    bg='#313244',
                                    wraplength=600)
        self.result_label.pack(padx=(10, 10), pady=(0, 10))
    
    def setup_styles(self):
        """Modern stil ayarlarını yapılandır"""
        style = ttk.Style()
        
        # Progress bar stili
        style.theme_use('clam')
        style.configure('Custom.Horizontal.TProgressbar',
                       background='#89b4fa',
                       troughcolor='#45475a',
                       borderwidth=0,
                       lightcolor='#89b4fa',
                       darkcolor='#89b4fa')
    
    def create_section(self, parent, title, show_initially=True):
        """Modern bölüm oluşturucu"""
        section_frame = tk.Frame(parent, bg='#1e1e2e')
        section_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Başlık çerçevesi
        title_frame = tk.Frame(section_frame, bg='#313244', relief='flat', bd=1)
        title_frame.pack(fill=tk.X)
        
        title_label = tk.Label(title_frame, 
                              text=title,
                              font=('Segoe UI', 12, 'bold'),
                              fg='#cdd6f4',
                              bg='#313244',
                              pady=12)
        title_label.pack()
        
        # İçerik çerçevesi
        content_frame = tk.Frame(section_frame, bg='#313244', relief='flat', bd=1)
        if show_initially:
            content_frame.pack(fill=tk.X)
        
        return content_frame
    
    def add_hover_effect(self, widget, hover_color, normal_color):
        """Buton hover efekti ekle"""
        def on_enter(e):
            widget.config(bg=hover_color)
        
        def on_leave(e):
            widget.config(bg=normal_color)
        
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
        
    def select_video(self):
        filename = filedialog.askopenfilename(
            title="Video Dosyası Seçin",
            filetypes=[
                ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv *.flv *.webm"),
                ("MP4 files", "*.mp4"),
                ("AVI files", "*.avi"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.video_path_var.set(filename)
            self.status_label.config(text=f"✅ Video seçildi: {os.path.basename(filename)}", fg='#a6e3a1')
    
    def select_output(self):
        folder = filedialog.askdirectory(title="Çıktı Klasörü Seçin")
        if folder:
            self.output_path_var.set(folder)
            self.status_label.config(text=f"📁 Çıktı klasörü seçildi: {os.path.basename(folder)}", fg='#a6e3a1')
    
    def start_extraction(self):
        video_path = self.video_path_var.get().strip()
        output_path = self.output_path_var.get().strip()
        
        if not video_path:
            messagebox.showerror("Hata", "Lütfen bir video dosyası seçin!")
            return
        
        if not os.path.exists(video_path):
            messagebox.showerror("Hata", "Seçilen video dosyası bulunamadı!")
            return
        
        if not output_path:
            output_path = "images"
            self.output_path_var.set(output_path)
        
        # İşlemi ayrı thread'de çalıştır
        self.process_btn.config(state='disabled', text='⏳ İşleniyor...', bg='#6c7086')
        self.result_label.config(text="")
        
        thread = threading.Thread(target=self.extract_frames, args=(video_path, output_path))
        thread.daemon = True
        thread.start()
    
    def extract_frames(self, video_path, output_path):
        try:
            # Ayarları al
            interval = float(self.interval_var.get())
            quality = int(self.quality_var.get())
            
            # Çıktı klasörünü oluştur
            Path(output_path).mkdir(parents=True, exist_ok=True)
            
            # Video'yu aç
            cap = cv2.VideoCapture(video_path)
            
            if not cap.isOpened():
                self.root.after(0, lambda: messagebox.showerror("Hata", "Video dosyası açılamadı!"))
                return
            
            # Video bilgilerini al
            fps = cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            
            if fps <= 0:
                fps = 30  # Varsayılan FPS
            
            duration = total_frames / fps
            
            # Kaç kare alınacağını hesapla
            total_captures = int(duration / interval)
            
            self.root.after(0, lambda: self.status_label.config(
                text=f"🎬 Video süresi: {duration:.1f} saniye - {interval} saniye aralıkla {total_captures} kare alınacak", fg='#89dceb'))
            self.root.after(0, lambda: self.progress.config(maximum=total_captures))
            
            frame_count = 0
            current_time = 0.0
            
            while current_time < duration:
                # Belirtilen zamandaki kareyi al
                frame_number = int(current_time * fps)
                cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
                
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Kareyi kaydet
                time_str = f"{current_time:.1f}".replace(".", "_")
                filename = f"frame_{time_str}s.jpg"
                filepath = os.path.join(output_path, filename)
                
                # Resmi belirtilen kalitede kaydet
                success = cv2.imwrite(filepath, frame, [cv2.IMWRITE_JPEG_QUALITY, quality])
                
                if success:
                    frame_count += 1
                
                # İlerleme güncelle
                self.root.after(0, lambda v=frame_count: self.progress.config(value=v))
                self.root.after(0, lambda c=frame_count, t=total_captures, ct=current_time: 
                               self.status_label.config(text=f"⚡ İşleniyor... {c}/{t} kare - {ct:.1f} saniye", fg='#f9e2af'))
                
                # Bir sonraki zaman noktasına geç
                current_time += interval
            
            cap.release()
            
            # İşlem tamamlandı
            success_msg = f"🎉 Tamamlandı! {frame_count} kare başarıyla kaydedildi."
            self.root.after(0, lambda: self.status_label.config(text=success_msg, fg='#a6e3a1'))
            self.root.after(0, lambda: self.result_label.config(text=f"✅ {frame_count} kare başarıyla kaydedildi! 🎯"))
            self.root.after(0, lambda: messagebox.showinfo("🎉 Başarılı", 
                                                          f"🎬 {frame_count} kare başarıyla kaydedildi!\n\n⏱️ Aralık: {interval} saniye\n🎨 Kalite: {quality}%\n📁 Konum: {output_path}"))
            
        except Exception as e:
            error_msg = f"❌ Hata oluştu: {str(e)}"
            self.root.after(0, lambda: self.status_label.config(text=error_msg, fg='#f38ba8'))
            self.root.after(0, lambda: messagebox.showerror("❌ Hata", f"Bir hata oluştu:\n\n{str(e)}"))
        finally:
            self.root.after(0, lambda: self.process_btn.config(state='normal', text='🚀 Kareleri Çıkar', bg='#cba6f7'))

def main():
    root = tk.Tk()
    
    # Pencereyi ekranın ortasına yerleştir
    root.update_idletasks()
    width = 650
    height = 480
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Uygulama ikonu
    try:
        root.iconbitmap('app_icon.ico')
        print("✅ İkon yüklendi: app_icon.ico")
    except Exception as e:
        print(f"⚠️ İkon yüklenemedi: {e}")
        # Alternatif olarak PNG ikon dene
        try:
            icon_photo = tk.PhotoImage(file='icon_64.png')
            root.iconphoto(False, icon_photo)
            print("✅ PNG ikon yüklendi: icon_64.png")
        except:
            print("ℹ️ Varsayılan ikon kullanılıyor")
    
    app = VideoFrameExtractor(root)
    root.mainloop()

if __name__ == "__main__":
    main()