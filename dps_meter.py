import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
from datetime import datetime
from combat_parser import CombatLogParser

try:
    from screen_capture import ScreenCapture
    SCREEN_CAPTURE_AVAILABLE = True
except ImportError:
    SCREEN_CAPTURE_AVAILABLE = False
    print("Screen capture not available. Install dependencies: pip install -r requirements.txt")


class DPSMeterGUI:
    """GUI application for the DPS meter"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Aion DPS Meter - Real-time Monitor")
        self.root.geometry("900x700")
        
        self.parser = CombatLogParser()
        self.is_monitoring = False
        self.update_interval = 500  # milliseconds
        
        # Screen capture
        if SCREEN_CAPTURE_AVAILABLE:
            self.screen_capture = ScreenCapture()
        else:
            self.screen_capture = None
        
        self.setup_ui()
        self.update_display()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Aion DPS Meter - Real-time Monitor", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=10)
        
        # Status indicator
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=1, column=0, pady=5)
        
        ttk.Label(status_frame, text="Status:", font=('Arial', 10)).grid(row=0, column=0, padx=5)
        self.status_label = ttk.Label(status_frame, text="Ready", 
                                      font=('Arial', 10, 'bold'),
                                      foreground='gray')
        self.status_label.grid(row=0, column=1, padx=5)
        
        # Stats Frame
        stats_frame = ttk.LabelFrame(main_frame, text="Combat Statistics", padding="10")
        stats_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)
        stats_frame.columnconfigure(1, weight=1)
        stats_frame.columnconfigure(3, weight=1)
        
        # DPS Display (large and prominent)
        ttk.Label(stats_frame, text="DPS:", font=('Arial', 12, 'bold')).grid(
            row=0, column=0, sticky=tk.W, padx=5)
        self.dps_label = ttk.Label(stats_frame, text="0.0", 
                                   font=('Arial', 20, 'bold'), 
                                   foreground='red')
        self.dps_label.grid(row=0, column=1, sticky=tk.W, padx=5)
        
        # Duration
        ttk.Label(stats_frame, text="Duration:", font=('Arial', 10)).grid(
            row=0, column=2, sticky=tk.E, padx=5)
        self.duration_label = ttk.Label(stats_frame, text="0s", font=('Arial', 10))
        self.duration_label.grid(row=0, column=3, sticky=tk.W, padx=5)
        
        # Total Damage
        ttk.Label(stats_frame, text="Total Damage:", font=('Arial', 10)).grid(
            row=1, column=0, sticky=tk.W, padx=5)
        self.total_damage_label = ttk.Label(stats_frame, text="0", font=('Arial', 10))
        self.total_damage_label.grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Total Hits
        ttk.Label(stats_frame, text="Total Hits:", font=('Arial', 10)).grid(
            row=1, column=2, sticky=tk.E, padx=5)
        self.total_hits_label = ttk.Label(stats_frame, text="0", font=('Arial', 10))
        self.total_hits_label.grid(row=1, column=3, sticky=tk.W, padx=5)
        
        # Crit Rate
        ttk.Label(stats_frame, text="Crit Rate:", font=('Arial', 10)).grid(
            row=2, column=0, sticky=tk.W, padx=5)
        self.crit_rate_label = ttk.Label(stats_frame, text="0.0%", font=('Arial', 10))
        self.crit_rate_label.grid(row=2, column=1, sticky=tk.W, padx=5)
        
        # Average Damage
        ttk.Label(stats_frame, text="Avg Damage:", font=('Arial', 10)).grid(
            row=2, column=2, sticky=tk.E, padx=5)
        self.avg_damage_label = ttk.Label(stats_frame, text="0.0", font=('Arial', 10))
        self.avg_damage_label.grid(row=2, column=3, sticky=tk.W, padx=5)
        
        # Skill Breakdown Frame
        skill_frame = ttk.LabelFrame(main_frame, text="Skill Breakdown", padding="10")
        skill_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        skill_frame.columnconfigure(0, weight=1)
        skill_frame.rowconfigure(0, weight=1)
        
        # Skill Treeview
        self.skill_tree = ttk.Treeview(skill_frame, 
                                       columns=('Damage', 'Hits', 'Crits', 'Avg', 'DPS%'),
                                       show='tree headings',
                                       height=8)
        self.skill_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for skill tree
        skill_scroll = ttk.Scrollbar(skill_frame, orient=tk.VERTICAL, 
                                    command=self.skill_tree.yview)
        skill_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.skill_tree.configure(yscrollcommand=skill_scroll.set)
        
        # Configure columns
        self.skill_tree.heading('#0', text='Skill Name')
        self.skill_tree.heading('Damage', text='Damage')
        self.skill_tree.heading('Hits', text='Hits')
        self.skill_tree.heading('Crits', text='Crits')
        self.skill_tree.heading('Avg', text='Avg')
        self.skill_tree.heading('DPS%', text='% of DPS')
        
        self.skill_tree.column('#0', width=200)
        self.skill_tree.column('Damage', width=100, anchor=tk.E)
        self.skill_tree.column('Hits', width=60, anchor=tk.E)
        self.skill_tree.column('Crits', width=60, anchor=tk.E)
        self.skill_tree.column('Avg', width=80, anchor=tk.E)
        self.skill_tree.column('DPS%', width=80, anchor=tk.E)
        
        # Screen Capture Controls (if available)
        if SCREEN_CAPTURE_AVAILABLE:
            capture_frame = ttk.LabelFrame(main_frame, text="Screen Capture Mode", padding="10")
            capture_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=5)
            
            # Instructions
            instructions = ("1. Position your game window so the combat log is visible\n"
                          "2. Click 'Select Region' and enter the coordinates of your combat log\n"
                          "3. Click 'Start Monitoring' to begin automatic DPS tracking")
            ttk.Label(capture_frame, text=instructions, justify=tk.LEFT).grid(
                row=0, column=0, columnspan=4, pady=5, sticky=tk.W)
            
            # Region input
            region_input_frame = ttk.Frame(capture_frame)
            region_input_frame.grid(row=1, column=0, columnspan=4, pady=5)
            
            ttk.Label(region_input_frame, text="X:").grid(row=0, column=0, padx=2)
            self.region_x = ttk.Entry(region_input_frame, width=6)
            self.region_x.grid(row=0, column=1, padx=2)
            self.region_x.insert(0, "100")
            
            ttk.Label(region_input_frame, text="Y:").grid(row=0, column=2, padx=2)
            self.region_y = ttk.Entry(region_input_frame, width=6)
            self.region_y.grid(row=0, column=3, padx=2)
            self.region_y.insert(0, "100")
            
            ttk.Label(region_input_frame, text="Width:").grid(row=0, column=4, padx=2)
            self.region_width = ttk.Entry(region_input_frame, width=6)
            self.region_width.grid(row=0, column=5, padx=2)
            self.region_width.insert(0, "600")
            
            ttk.Label(region_input_frame, text="Height:").grid(row=0, column=6, padx=2)
            self.region_height = ttk.Entry(region_input_frame, width=6)
            self.region_height.grid(row=0, column=7, padx=2)
            self.region_height.insert(0, "400")
            
            # Capture speed setting
            speed_frame = ttk.Frame(capture_frame)
            speed_frame.grid(row=2, column=0, columnspan=4, pady=5)
            
            ttk.Label(speed_frame, text="Capture Speed:").grid(row=0, column=0, padx=5)
            self.speed_var = tk.StringVar(value="fast")
            speed_options = [
                ("Very Fast (0.05s - 20 FPS)", "very_fast"),
                ("Fast (0.1s - 10 FPS)", "fast"),
                ("Normal (0.2s - 5 FPS)", "normal"),
                ("Slow (0.5s - 2 FPS)", "slow")
            ]
            speed_menu = ttk.Combobox(speed_frame, textvariable=self.speed_var, 
                                     values=[opt[1] for opt in speed_options],
                                     state="readonly", width=12)
            speed_menu.grid(row=0, column=1, padx=5)
            ttk.Label(speed_frame, text="(Faster = more CPU)", 
                     font=('Arial', 8), foreground='gray').grid(row=0, column=2, padx=5)
            
            # Capture buttons
            capture_btn_frame = ttk.Frame(capture_frame)
            capture_btn_frame.grid(row=3, column=0, columnspan=4, pady=5)
            
            self.test_capture_btn = ttk.Button(capture_btn_frame, text="Test Capture",
                                              command=self.test_screen_capture)
            self.test_capture_btn.grid(row=0, column=0, padx=5)
            
            self.start_monitor_btn = ttk.Button(capture_btn_frame, text="Start Monitoring",
                                               command=self.toggle_monitoring)
            self.start_monitor_btn.grid(row=0, column=1, padx=5)
        
        # Combat Log Input Frame (for manual mode)
        input_frame = ttk.LabelFrame(main_frame, text="Manual Log Input (Optional)", padding="10")
        input_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)
        
        # Text area for pasting combat logs
        self.log_input = scrolledtext.ScrolledText(input_frame, height=6, 
                                                   wrap=tk.WORD)
        self.log_input.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Button Frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, pady=10)
        
        # Buttons
        self.parse_button = ttk.Button(button_frame, text="Parse Log", 
                                      command=self.parse_log)
        self.parse_button.grid(row=0, column=0, padx=5)
        
        self.reset_button = ttk.Button(button_frame, text="Reset Stats", 
                                      command=self.reset_stats)
        self.reset_button.grid(row=0, column=1, padx=5)
        
        self.clear_button = ttk.Button(button_frame, text="Clear Input", 
                                      command=self.clear_input)
        self.clear_button.grid(row=0, column=2, padx=5)
        
    def test_screen_capture(self):
        """Test the screen capture with current region settings"""
        if not SCREEN_CAPTURE_AVAILABLE:
            messagebox.showerror("Not Available", 
                               "Screen capture is not available. Install dependencies:\n"
                               "pip install -r requirements.txt")
            return
            
        try:
            x = int(self.region_x.get())
            y = int(self.region_y.get())
            width = int(self.region_width.get())
            height = int(self.region_height.get())
            
            self.screen_capture.set_region(x, y, width, height)
            
            # Capture and save test image
            test_img = self.screen_capture.test_capture()
            test_img.save("test_capture.png")
            
            # Try to extract text
            lines = self.screen_capture.capture_text()
            
            result_msg = f"Test capture saved as 'test_capture.png'\n\n"
            result_msg += f"Detected {len(lines)} lines:\n"
            result_msg += "\n".join(lines[:10])  # Show first 10 lines
            
            messagebox.showinfo("Test Capture", result_msg)
            
        except ValueError as e:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for region coordinates.")
        except Exception as e:
            messagebox.showerror("Error", f"Error during test capture: {str(e)}")
    
    def toggle_monitoring(self):
        """Start or stop screen monitoring"""
        if not SCREEN_CAPTURE_AVAILABLE:
            messagebox.showerror("Not Available", 
                               "Screen capture is not available. Install dependencies:\n"
                               "pip install -r requirements.txt")
            return
            
        if self.is_monitoring:
            # Stop monitoring
            self.screen_capture.stop_monitoring()
            self.is_monitoring = False
            self.start_monitor_btn.config(text="Start Monitoring")
            self.status_label.config(text="Stopped", foreground='red')
        else:
            # Start monitoring
            try:
                x = int(self.region_x.get())
                y = int(self.region_y.get())
                width = int(self.region_width.get())
                height = int(self.region_height.get())
                
                # Set capture speed based on selection
                speed_map = {
                    "very_fast": 0.05,
                    "fast": 0.1,
                    "normal": 0.2,
                    "slow": 0.5
                }
                self.screen_capture.capture_interval = speed_map.get(self.speed_var.get(), 0.1)
                
                self.screen_capture.set_region(x, y, width, height)
                self.screen_capture.start_monitoring(self.on_new_combat_text)
                
                self.is_monitoring = True
                self.start_monitor_btn.config(text="Stop Monitoring")
                self.status_label.config(text="Monitoring...", foreground='green')
                
            except ValueError:
                messagebox.showerror("Invalid Input", 
                                   "Please enter valid numbers for region coordinates.")
            except Exception as e:
                messagebox.showerror("Error", f"Error starting monitor: {str(e)}")
    
    def on_new_combat_text(self, lines: list):
        """Callback when new combat text is captured"""
        # Parse the new lines
        for line in lines:
            self.parser.parse_line(line)
        
        # Update will happen automatically via the periodic update_display
        
    def parse_log(self):
        """Parse the combat log from the text input"""
        log_text = self.log_input.get("1.0", tk.END)
        lines = [line.strip() for line in log_text.split('\n') if line.strip()]
        
        if not lines:
            messagebox.showwarning("No Data", "Please paste combat log entries first.")
            return
        
        parsed_count = self.parser.parse_lines(lines)
        self.update_display()
        
        messagebox.showinfo("Parse Complete", 
                          f"Successfully parsed {parsed_count} combat log entries.")
        
    def reset_stats(self):
        """Reset all statistics"""
        if messagebox.askyesno("Reset Stats", "Are you sure you want to reset all statistics?"):
            self.parser.reset()
            self.update_display()
            if self.is_monitoring:
                self.status_label.config(text="Monitoring... (Reset)", foreground='green')
            
    def clear_input(self):
        """Clear the input text area"""
        self.log_input.delete("1.0", tk.END)
        
    def update_display(self):
        """Update all display elements with current statistics"""
        summary = self.parser.get_summary()
        
        # Update main stats
        self.dps_label.config(text=f"{summary['dps']:.1f}")
        self.duration_label.config(text=f"{summary['duration']:.1f}s")
        self.total_damage_label.config(text=f"{summary['total_damage']:,}")
        self.total_hits_label.config(text=f"{summary['total_hits']}")
        self.crit_rate_label.config(text=f"{summary['crit_rate']:.1f}%")
        self.avg_damage_label.config(text=f"{summary['average_damage']:.1f}")
        
        # Update skill breakdown
        self.skill_tree.delete(*self.skill_tree.get_children())
        
        skill_breakdown = summary['skill_breakdown']
        total_damage = summary['total_damage']
        
        # Sort skills by damage (descending)
        sorted_skills = sorted(skill_breakdown.items(), 
                              key=lambda x: x[1], reverse=True)
        
        for skill_name, damage in sorted_skills:
            hits = self.parser.stats.skill_hits[skill_name]
            crits = self.parser.stats.skill_crits[skill_name]
            avg = damage / hits if hits > 0 else 0
            dps_percent = (damage / total_damage * 100) if total_damage > 0 else 0
            
            self.skill_tree.insert('', tk.END, text=skill_name,
                                  values=(f"{damage:,}", hits, crits, 
                                         f"{avg:.1f}", f"{dps_percent:.1f}%"))
        
        # Schedule next update
        self.root.after(self.update_interval, self.update_display)


def main():
    """Main entry point for the application"""
    root = tk.Tk()
    app = DPSMeterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
