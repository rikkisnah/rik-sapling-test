fn main() {
    
    let width = 5.0;
    let height = 10.0;
    println!("Area: {}", area(width, height));
}

fn area(width: f64, height: f64) -> f64 {
    width * height
}