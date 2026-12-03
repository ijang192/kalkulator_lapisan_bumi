import math;
print("Kalkulator Preliminary Reference Earth Model");

print("\nInput");
PREM1=int(input("Radius (m) 0 - 6371000:"));
assert 0<=PREM1<=6371000,"Radius harus antara 0 dan 6371000 meter.";

print("\nOutput 1");
PREM2=PREM1/1000;
print("Radius (km):",PREM2);
PREM3=6371000-PREM1;
print("Kedalaman (m):",PREM3);
PREM4=PREM1/6371000;
print("Radius yang Dinormalisasi (x):",PREM4);

PREM5,PREM6,PREM8,PREM10,PREM12,PREM14,PREM16,PREM17,PREM18=("1 Inti Dalam",13.0885-8.8381*PREM4**2,11.2622-6.364*PREM4**2,11.2622-6.364*PREM4**2,3.6678-4.4475*PREM4**2,3.6678-4.4475*PREM4**2,84.6,1327.7,1) if PREM2<1221.5 else ("2 Inti Luar",12.5815-1.2638*PREM4-3.6426*PREM4**2-5.5281*PREM4**3,11.0487-4.0362*PREM4+4.8023*PREM4**2-13.5732*PREM4**3,11.0487-4.0362*PREM4+4.8023*PREM4**2-13.5732*PREM4**3,0,0,"Tak Terhingga",57823,1) if PREM2<3480 else ("3 Mantel Bawah I",7.9565-6.4761*PREM4+5.5283*PREM4**2-3.0807*PREM4**3,15.3891-5.3181*PREM4+5.5242*PREM4**2-2.5514*PREM4**3,15.3891-5.3181*PREM4+5.5242*PREM4**2-2.5514*PREM4**3,6.9254+1.4672*PREM4-2.0834*PREM4**2+0.9783*PREM4**3,6.9254+1.4672*PREM4-2.0834*PREM4**2+0.9783*PREM4**3,312,57823,1) if PREM2<3630 else ("4 Mantel Bawah II",7.9565-6.4761*PREM4+5.5283*PREM4**2-3.0807*PREM4**3,24.9520-40.4673*PREM4+51.4832*PREM4**2-26.6419*PREM4**3,24.9520-40.4673*PREM4+51.4832*PREM4**2-26.6419*PREM4**3,11.1671-13.7818*PREM4+17.4575*PREM4**2-9.2777*PREM4**3,11.1671-13.7818*PREM4+17.4575*PREM4**2-9.2777*PREM4**3,312,57823,1) if PREM2<5600 else ("5 Mantel Bawah III",7.9565-6.4761*PREM4+5.5283*PREM4**2-3.0807*PREM4**3,29.2766-23.6027*PREM4+5.5242*PREM4**2-2.5514*PREM4**3,29.2766-23.6027*PREM4+5.5242*PREM4**2-2.5514*PREM4**3,22.3459-17.2473*PREM4-2.0834*PREM4**2+0.9783*PREM4**3,22.3459-17.2473*PREM4-2.0834*PREM4**2+0.9783*PREM4**3,312,57823,1) if PREM2<5701 else ("6 Zona Transisi I",5.3197-1.4836*PREM4,19.0957-9.8672*PREM4,19.0957-9.8672*PREM4,9.9839-4.9324*PREM4,9.9839-4.9324*PREM4,143,57823,1) if PREM2<5771 else ("7 Zona Transisi II",11.2494-8.0298*PREM4,39.7027-32.6166*PREM4,39.7027-32.6166*PREM4,22.3512-18.5856*PREM4,22.3512-18.5856*PREM4,143,57823,1) if PREM2<5971 else ("8 Zona Transisi III",7.1089-3.8045*PREM4,20.3926-12.2569*PREM4,20.3926-12.2569*PREM4,8.9496-4.4597*PREM4,8.9496-4.4597*PREM4,143,57823,1) if PREM2<6151 else ("9 Zona Kecepatan Rendah",2.691+0.6924*PREM4,0.8317+7.218*PREM4,3.5908+4.6172*PREM4,5.8582-1.4678*PREM4,-1.0839+5.7176*PREM4,80,57823,3.3687-2.4778*PREM4) if PREM2<6291 else ("10 LID Litosfer",2.691+0.6924*PREM4,0.8317+7.218*PREM4,3.5908+4.6172*PREM4,5.8582-1.4678*PREM4,-1.0839+5.7176*PREM4,600,57823,3.3687-2.4778*PREM4) if PREM2<6346.6 else ("11 Kerak I",2.9,6.8,6.8,3.9,3.9,600,57823,1) if PREM2<6356 else ("12 Kerak II",2.6,5.8,5.8,3.2,3.2,600,57823,1) if PREM2<6368 else ("13 Lautan",1.02,1.45,1.45,0,0,"Tak Terhingga",57823,1);

print("\nOutput 2");
print("Nama Lapisan:",PREM5);
print("Rho = Massa Jenis (g/cm³):",PREM6);
PREM7=PREM6*1000;
print("Rho = Massa Jenis (kg/m³):",PREM7);
print("V_PV = Kecepatan Gelombang P Vertikal (km/s):",PREM8);
PREM9=PREM8*1000;
print("V_PV = Kecepatan Gelombang P Vertikal (m/s):",PREM9);
print("V_PH = Kecepatan Gelombang P Horizontal (km/s):",PREM10);
PREM11=PREM10*1000;
print("V_PH = Kecepatan Gelombang P Horizontal (m/s):",PREM11);
print("V_SV = Kecepatan Gelombang S Vertikal (km/s):",PREM12);
PREM13=PREM12*1000;
print("V_SV = Kecepatan Gelombang S Vertikal (m/s):",PREM13);
print("V_SH = Kecepatan Gelombang S Horizontal (km/s):",PREM14);
PREM15=PREM14*1000;
print("V_SH = Kecepatan Gelombang S Horizontal (m/s):",PREM15);
print("Q_mu = Faktor Kualitas Geser:",PREM16);
print("Q_K = Faktor Kualitas Bulk:",PREM17);
print("Eta = Anisotropi:",PREM18);

PREM19=PREM7*(4*PREM11**2+PREM9**2+4*PREM18*(PREM11**2-2*PREM13**2)-4*PREM15**2)/9;
print("Kappa = Modulus Bulk (Pascal):",PREM19);
PREM20=PREM7*PREM13**2;
print("Mu_V = Modulus Geser Vertikal (Pascal):",PREM20);
PREM21=PREM7*PREM15**2;
print("Mu_H = Modulus Geser Horizontal (Pascal):",PREM21);
PREM22=(PREM19/PREM7)**0.5;
print("Kelajuan Bunyi Bulk (m/s):",PREM22);


print("\nOutput 3");

PREM23=4*math.pi*6371000**3*(
(13088.5/3)*(12215/63710)**3
-(8838.1/5)*(12215/63710)**5);
print("Massa Lapisan 1 Inti Dalam (kg):",PREM23);

PREM24=4*math.pi*6371000**3*(
(12581.5/3)*((3480/6371)**3-(12215/63710)**3)
-(1263.8/4)*((3480/6371)**4-(12215/63710)**4)
-(3642.6/5)*((3480/6371)**5-(12215/63710)**5)
-(5528.1/6)*((3480/6371)**6-(12215/63710)**6));
print("Massa Lapisan 2 Inti Luar (kg):",PREM24);

PREM25=4*math.pi*6371000**3*(
(7956.5/3)*((5701/6371)**3-(3480/6371)**3)
-(6476.1/4)*((5701/6371)**4-(3480/6371)**4)
+(5528.3/5)*((5701/6371)**5-(3480/6371)**5)
-(3080.7/6)*((5701/6371)**6-(3480/6371)**6));
print("Massa Lapisan [3 Mantel Bawah I + 4 Mantel Bawah II + 5 Mantel Bawah III] (kg):",PREM25);

PREM26=4*math.pi*6371000**3*(
(5319.7/3)*((5771/6371)**3-(5701/6371)**3)
-(1483.6/4)*((5771/6371)**4-(5701/6371)**4));
print("Massa Lapisan 6 Zona Transisi I (kg):",PREM26);

PREM27=4*math.pi*6371000**3*(
(11249.4/3)*((5971/6371)**3-(5771/6371)**3)
-(8029.8/4)*((5971/6371)**4-(5771/6371)**4));
print("Massa Lapisan 7 Zona Transisi II (kg):",PREM27);

PREM28=4*math.pi*6371000**3*(
(7108.9/3)*((6151/6371)**3-(5971/6371)**3)
-(3804.5/4)*((6151/6371)**4-(5971/6371)**4));
print("Massa Lapisan 8 Zona Transisi III (kg):",PREM28);

PREM29=4*math.pi*6371000**3*(
(2691/3)*((63466/63710)**3-(6151/6371)**3)
+(692.4/4)*((63466/63710)**4-(6151/6371)**4));
print("Massa Lapisan [9 Zona Kecepatan Rendah + 10 LID Litosfer] (kg):",PREM29);

PREM30=4*math.pi*6371000**3*(
(2900/3)*((6356/6371)**3-(63466/63710)**3));
print("Massa Lapisan 11 Kerak I (kg):",PREM30);

PREM31=4*math.pi*6371000**3*(
(2600/3)*((6368/6371)**3-(6356/6371)**3));
print("Massa Lapisan 12 Kerak II (kg)",PREM31);

PREM32=4*math.pi*6371000**3*(
(1020/3)*(1-(6368/6371)**3));
print("Massa Lapisan 13 Lautan (kg)",PREM32);

PREM33=PREM23+PREM24+PREM25+PREM26+PREM27+PREM28+PREM29+PREM30+PREM31+PREM32;
print("Massa Bumi (kg)",PREM33);

def PREM34(r): return (4*math.pi*6371000**3*((13088.5/3)*(r/6371000)**3-(8838.1/5)*(r/6371000)**5)) if r<1221500 else (PREM23+4*math.pi*6371000**3*((12581.5/3)*((r/6371000)**3-(12215/63710)**3)-(1263.8/4)*((r/6371000)**4-(12215/63710)**4)-(3642.6/5)*((r/6371000)**5-(12215/63710)**5)-(5528.1/6)*((r/6371000)**6-(12215/63710)**6))) if r<3480000 else (PREM23+PREM24+4*math.pi*6371000**3*((7956.5/3)*((r/6371000)**3-(3480/6371)**3)-(6476.1/4)*((r/6371000)**4-(3480/6371)**4)+(5528.3/5)*((r/6371000)**5-(3480/6371)**5)-(3080.7/6)*((r/6371000)**6-(3480/6371)**6))) if r<5701000 else (PREM23+PREM24+PREM25+4*math.pi*6371000**3*((5319.7/3)*((r/6371000)**3-(5701/6371)**3)-(1483.6/4)*((r/6371000)**4-(5701/6371)**4))) if r<5771000 else (PREM23+PREM24+PREM25+PREM26+4*math.pi*6371000**3*((11249.4/3)*((r/6371000)**3-(5771/6371)**3)-(8029.8/4)*((r/6371000)**4-(5771/6371)**4))) if r<5971000 else (PREM23+PREM24+PREM25+PREM26+PREM27+4*math.pi*6371000**3*((7108.9/3)*((r/6371000)**3-(5971/6371)**3)-(3804.5/4)*((r/6371000)**4-(5971/6371)**4))) if r<6151000 else (PREM23+PREM24+PREM25+PREM26+PREM27+PREM28+4*math.pi*6371000**3*((2691/3)*((r/6371000)**3-(6151/6371)**3)+(692.4/4)*((r/6371000)**4-(6151/6371)**4))) if r<6346600 else (PREM23+PREM24+PREM25+PREM26+PREM27+PREM28+PREM29+4*math.pi*6371000**3*((2900/3)*((r/6371000)**3-(63466/63710)**3))) if r<6356000 else (PREM23+PREM24+PREM25+PREM26+PREM27+PREM28+PREM29+PREM30+4*math.pi*6371000**3*((2600/3)*((r/6371000)**3-(6356/6371)**3))) if r<6368000 else(PREM23+PREM24+PREM25+PREM26+PREM27+PREM28+PREM29+PREM30+PREM31+4*math.pi*6371000**3*((1020/3)*((r/6371000)**3-(6368/6371)**3)));
print("Massa yang Dilingkupi (kg):",PREM34(PREM1));

PREM35=6.6743E-11*PREM33/6371000**2;
print("Percepatan Gravitasi di Permukaan Bumi (m/s²):", PREM35);

PREM36=(0) if PREM1==0 else (6.6743E-11*PREM34(PREM1)/PREM1**2);
print("Percepatan Gravitasi (m/s²):",PREM36);


#Integral tekanan dihitung secara analitis

#Radius (m) dan Polinomial Massa Jenis
PREM37=[1221500,13088.5,0,-8838.1,0,
3480000,12581.5,-1263.8,-3642.6,-5528.1,
5701000,7956.5,-6476.1,5528.3,-3080.7,
5771000,5319.7,-1483.6,0,0,
5971000,11249.4,-8029.8,0,0,
6151000,7108.9,-3804.5,0,0,
6346600,2691,692.4,0,0,
6356000,2900,0,0,0,
6368000,2600,0,0,0,
6371000,1020,0,0,0];

def PREM38(r): return 4*math.pi*6.6743E-11*6371000**2*sum(sum(PREM51*PREM49[PREM52]*(PREM39(PREM52-2,PREM47)-PREM39(PREM52-2,PREM50)) if PREM51 else 0 for PREM52 in range(4))+sum(PREM49[PREM52]*PREM49[PREM53]/(PREM53+3)*(PREM39(PREM52+PREM53+1,PREM47)-PREM39(PREM52+PREM53+1,PREM50)) for PREM52 in range(4) for PREM53 in range(4)) for PREM39 in [lambda PREM40,PREM41:math.log(PREM41) if PREM40==-1 else PREM41**(PREM40+1)/(PREM40+1)] for PREM42 in [lambda PREM43,PREM44:sum(PREM43[PREM45]*PREM44**(PREM45+3)/(PREM45+3) for PREM45 in range(4))] for PREM46 in range(10) for PREM47 in [PREM37[5*PREM46]/6371000] if PREM47>r/6371000 for PREM48 in [PREM37[5*PREM46-5]/6371000 if PREM46 else 0] for PREM49 in [PREM37[5*PREM46+1:5*PREM46+5]] for PREM50 in [max(r/6371000,PREM48)] for PREM51 in [sum((PREM23,PREM24,PREM25,PREM26,PREM27,PREM28,PREM29,PREM30,PREM31,PREM32)[:PREM46])/(4*math.pi*6371000**3)-PREM42(PREM49,PREM48)]);

print("Tekanan (Pascal), integral dihitung secara analitis:",PREM38(PREM1));
PREM54=PREM38(0);
print("Tekanan di pusat Bumi (Pascal), integral dihitung secara analitis:",PREM54);


#Integral tekanan dihitung sebagai penjumlahan, integral diinterpretasikan sebagai sigma

#Massa Jenis (kg/m³)
def PREM55(r): return (13088.5-8838.1*(r/6371000)**2) if r<1221500 else (12581.5-1263.8*(r/6371000)-3642.6*(r/6371000)**2-5528.1*(r/6371000)**3) if r<3480000 else (7956.5-6476.1*(r/6371000)+5528.3*(r/6371000)**2-3080.7*(r/6371000)**3) if r<5701000 else (5319.7-1483.6*(r/6371000)) if r<5771000 else (11249.4-8029.8*(r/6371000)) if r<5971000 else (7108.9-3804.5*(r/6371000)) if r<6151000 else (2691+692.4*(r/6371000)) if r<6346600 else 2900 if r<6356000 else 2600 if r<6368000 else 1020;

#6.6743E-11*integral(PREM1;6371000;PREM34(r)*PREM53(r)/r**2;d r)
def PREM56(r): return 0 if r==0 else PREM34(r)*PREM55(r)/r**2;

#Aturan Trapesium
PREM57=6.6743E-11*sum(0.5*(PREM56(r)+PREM56(r+1)) for r in range(PREM1,6371000));
print("Tekanan (Pascal), integral dihitung sebagai penjumlahan:", PREM57);
PREM58=6.6743E-11*sum(0.5*(PREM56(r)+PREM56(r+1)) for r in range(0,6371000));
print("Tekanan di pusat Bumi (Pascal), integral dihitung sebagai penjumlahan:", PREM58);