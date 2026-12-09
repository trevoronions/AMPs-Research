from pathlib import Path
import pandas as pd


# change final path and what type of data you are consolidating
savePath = Path(r"D:\GRC4.067 test results\Comparison")
fileName = 'permstrain_GRC4x067_SA475_NFA.xlsx'
setting = 'PermeabilityVStrain'

# settings for lcr
LCR_Parameters = ['Q', 'Ls', 'Theta', 'R', 'X', 'Z']
# settings for hysteresis
Hysteresis_Parameters = ['H_10', 'B_10']


df_array = {}
for i in range(7):
    strain = 150 + 50 * i
    df_array[i] = pd.read_csv(Path(r"D:\GRC4.067 test results") /
                    Path(f"GRC4x067_SA{strain}MPa-475C_N2_NF450C_10min_20kHz").with_suffix(".csv")) #Create data frame for all



match setting:
    case 'LCR':
        with pd.ExcelWriter(savePath / fileName, engine='openpyxl') as writer:

            for parameter in LCR_Parameters:

                parameter_df = pd.DataFrame({
                    'Frequency': df_array[0]['Frequency'],
                    **{f'{150 + 50*i} MPa': df_array[i][parameter] # ** dict unpacking because one column is dynamic and the first freq is const
                       for i in range(7)}
                })

                parameter_df.to_excel(
                    writer,
                    sheet_name=parameter,
                    index=False
                )

    case 'Hysteresis':
        df = pd.DataFrame({
            f'{150 + 50 * i} MPa {parameter}': df_array[i][parameter]
            for i in range(7)
            for parameter in Hysteresis_Parameters
        })
        df.to_excel(savePath / fileName, index=False)

    case 'PermeabilityVStrain':
        df = pd.DataFrame({
            f'{150 + 50 * i} MPa': df_array[i]["perm"]
            for i in range(7)
        })
        df.to_excel(savePath / fileName,index=False)


print('Completed')