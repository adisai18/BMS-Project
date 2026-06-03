import pandas as pd
import matplotlib.pyplot as plt

def run_plotter(filename):
    try:
        xl = pd.ExcelFile(filename)
        
        if 'Charging' in xl.sheet_names:
            df = pd.read_excel(xl, 'Charging')
            fig, ax1 = plt.subplots(figsize=(7, 5))
            ax1.plot(df['Time_hrs'], df['Voltage_24mA'], 'r-', label='Voltage (V)')
            ax1.set_ylabel('Voltage (V)', color='r')
            ax2 = ax1.twinx()
            ax2.plot(df['Time_hrs'], df['Capacity_24mA'], 'b--', label='Capacity (mAh)')
            ax2.plot(df['Time_hrs'], df['Current_24mA'], 'g:', label='Current (mA)')
            ax2.set_ylabel('Capacity / Current', color='b')
            plt.title('Charging Characteristics (LIR2450)')
            plt.grid(True)
            plt.savefig('Chart_1_Charging.png')
            print("Generated: Chart_1_Charging.png")

        if 'Discharge_Rate' in xl.sheet_names:
            df = pd.read_excel(xl, 'Discharge_Rate')
            plt.figure(figsize=(7, 5))
            for rate in ['V_0.2CmA', 'V_0.5CmA', 'V_1.0CmA']:
                plt.plot(df['Capacity_pct'], df[rate], label=rate)
            plt.axhline(y=2.75, color='black', linestyle='--', label='Cut-off 2.75V')
            plt.title('Discharge at Various Currents')
            plt.xlabel('Capacity (%)')
            plt.ylabel('Voltage (V)')
            plt.legend()
            plt.grid(True)
            plt.savefig('Chart_2_Discharge_Rates.png')
            print("Generated: Chart_2_Discharge_Rates.png")

        if 'Discharge_Temp' in xl.sheet_names:
            df = pd.read_excel(xl, 'Discharge_Temp')
            plt.figure(figsize=(7, 5))
            for temp in ['V_60C', 'V_20C', 'V_0C', 'V_neg10C']:
                plt.plot(df['Capacity_pct'], df[temp], label=temp)
            plt.title('Discharge at Various Temperatures')
            plt.xlabel('Capacity (%)')
            plt.ylabel('Voltage (V)')
            plt.legend()
            plt.grid(True)
            plt.savefig('Chart_3_Discharge_Temp.png')
            print("Generated: Chart_3_Discharge_Temp.png")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_plotter('battery_data.xlsx')