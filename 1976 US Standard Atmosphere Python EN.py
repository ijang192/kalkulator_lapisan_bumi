import math;
print("1976 US Standard Atmosphere Calculator 1");
B4=int(input("Geopotential Altitude (m) -5000 - 84852:"));
assert -5000<=B4<=84852,"Altitude must be between -5000 and 84852 meter.";

B8,B9=("1 Troposphere",288.15-0.0065*B4) if B4<=11000 else ("2 Tropopause",216.65) if B4<=20000 else ("3 Lower Stratosphere",216.65+0.001*(B4-20000)) if B4<=32000 else ("4 Upper Stratosphere",228.65+0.0028*(B4-32000)) if B4<=47000 else ("5 Stratopause",270.65) if B4<=51000 else ("6 Lower Mesosphere",270.65-0.0028*(B4-51000)) if B4<=71000 else ("7 Upper Mesosphere",214.65-0.002*(B4-71000)) if B4<84852 else ("8 Mesopause",186.946);
print("Layer Name:",B8);
print("Temperature (Kelvin):",B9);

P1=101325;
P2=P1*(216.65/288.15)**(-9.80665/(287.05307204706463*-0.0065));
P3=P2*math.exp(-9.80665*(20000-11000)/(287.05307204706463*216.65));
P4=P3*(228.65/216.65)**(-9.80665/(287.05307204706463*0.001));
P5=P4*(270.65/228.65)**(-9.80665/(287.05307204706463*0.0028));
P6=P5*math.exp(-9.80665*(51000-47000)/(287.05307204706463*270.65));
P7=P6*(214.65/270.65)**(-9.80665/(287.05307204706463*-0.0028));

B10=P1*(B9/288.15)**(-9.80665/(287.05307204706463*-0.0065)) if B4<=11000 else P2*math.exp(-9.80665*(B4-11000)/(287.05307204706463*216.65)) if B4<=20000 else P3*(B9/216.65)**(-9.80665/(287.05307204706463*0.001)) if B4<=32000 else P4*(B9/228.65)**(-9.80665/(287.05307204706463*0.0028)) if B4<=47000 else P5*math.exp(-9.80665*(B4-47000)/(287.05307204706463*270.65)) if B4<=51000 else P6*(B9/270.65)**(-9.80665/(287.05307204706463*-0.0028)) if B4<=71000 else P7*(B9/214.65)**(-9.80665/(287.05307204706463*-0.002)) if B4<84852 else P7*(186.946/214.65)**(-9.80665/(287.05307204706463*-0.002));
print("Pressure (Pascal):",B10);

B11=B10/(287.05307204706463*B9);
print("Density (kg/m³):",B11);
print("Speed of Sound (m/s) calculated from Temperature only:",math.sqrt(1.4*287.05307204706463*B9));
print("Speed of Sound (m/s) calculated from Pressure and Density:",math.sqrt((1.4*B10)/B11));
print("Gravity Acceleration (m/s²):",9.80665*(1-B4/6356766)**2);