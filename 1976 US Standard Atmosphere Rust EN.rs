use std::io::{self, Write};

fn main() {
println!("1976 US Standard Atmosphere Calculator 1");

let b4i:i32 = loop {
print!("Geopotential Altitude (m) -5000 - 84852: ");
io::stdout().flush().unwrap();
let mut input = String::new();
io::stdin().read_line(&mut input).unwrap();
match input.trim().parse::<i32>() {
Ok(value) if (-5000..=84852).contains(&value) => break value,_ => {
println!("Altitude must be between -5000 and 84852 meter.");}}};
let b4=b4i as f64;

let (b8,b9):(&str,f64)=
if b4<=11000.0 {
("1 Troposphere",288.15-0.0065*b4)}
else if b4<=20000.0 {
("2 Tropopause",216.65)}
else if b4<=32000.0 {
("3 Lower Stratosphere",216.65+0.001*(b4-20000.0))}
else if b4<=47000.0 {
("4 Upper Stratosphere",228.65+0.0028*(b4-32000.0))}
else if b4<=51000.0 {
("5 Stratopause",270.65)}
else if b4<=71000.0 {
("6 Lower Mesosphere",270.65-0.0028*(b4-51000.0))}
else if b4<84852.0 {
("7 Upper Mesosphere",214.65-0.002*(b4-71000.0))}
else {
("8 Mesopause",186.946)};
println!("Layer Name: {}", b8);
println!("Temperature (Kelvin): {}", b9);

let p1:f64=101325.0;
let p2=p1*(216.65_f64/288.15).powf(-9.80665/(287.05307204706463*-0.0065));
let p3=p2*(-9.80665_f64*(20000.0-11000.0)/(287.05307204706463*216.65)).exp();
let p4=p3*(228.65_f64/216.65).powf(-9.80665/(287.05307204706463*0.001));
let p5=p4*(270.65_f64/228.65).powf(-9.80665/(287.05307204706463*0.0028));
let p6=p5*(-9.80665_f64*(51000.0-47000.0)/(287.05307204706463*270.65)).exp();
let p7=p6*(214.65_f64/270.65).powf(-9.80665/(287.05307204706463*-0.0028));

let b10:f64=
if b4<=11000.0 {
p1*(b9/288.15).powf(-9.80665/(287.05307204706463*-0.0065))}
else if b4<=20000.0 {
p2*(-9.80665*(b4-11000.0)/(287.05307204706463*216.65)).exp()}
else if b4<=32000.0 {
p3*(b9/216.65).powf(-9.80665/(287.05307204706463*0.001))}
else if b4<=47000.0 {
p4*(b9/228.65).powf(-9.80665/(287.05307204706463*0.0028))}
else if b4<=51000.0 {
p5*(-9.80665*(b4-47000.0)/(287.05307204706463*270.65)).exp()}
else if b4<=71000.0 {
p6*(b9/270.65).powf(-9.80665/(287.05307204706463*-0.0028))}
else if b4<84852.0 {
p7*(b9/214.65).powf(-9.80665/(287.05307204706463*-0.002))}
else {
p7*(186.946_f64/214.65).powf(-9.80665/(287.05307204706463*-0.002))};
println!("Pressure (Pascal): {}",b10);

let b11:f64=b10/(287.05307204706463*b9);
println!("Density (kg/m³): {}",b11);

let b12:f64=(1.4*287.05307204706463*b9).sqrt();
println!("Speed of Sound (m/s) calculated from Temperature only: {}",b12);

let b13:f64=((1.4*b10)/b11).sqrt();
println!("Speed of Sound (m/s) calculated from Pressure and Density: {}",b13);

let b14:f64=9.80665*(1.0-b4/6356766.0).powi(2);
println!("Gravity Acceleration (m/s²): {}",b14);

println!("Press Enter to close ..."); std::io::Write::flush(&mut std::io::stdout()).unwrap(); let _ = std::io::stdin().read_line(&mut String::new());
}
