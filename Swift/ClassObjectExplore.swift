/*
Swift class that represents a Human

Stored instance properties: name, age, likesMusic
Stored type properties: planet
Instance methods: sayHello(), fullHello()

Usage: swiftc -o <executable name> <file name>
       ./<executable name>
*/
class Human {
    // Use "var" for mutable variables
    var name: String
    var age: Int
    var likesMusic: Bool?   // Optional property

    // We can compute a property
    var isAdult: Bool {
        return age >= 18
    }

    // Use "let" for immutable constants
    let dna: String = "🧬"
    static let planet = "Earth"     // Class property

    // Initializer (constructor)
    init(name: String, age: Int, likesMusic: Bool? = nil) {
        self.name = name
        self.age = age
        self.likesMusic = likesMusic
    }

    func sayHello() {
        print("Hello World!")
    }

    func fullHello() {
        print("Hello! My name is \(name) and I am \(age) years old.")
    }

    func greet(person: String) {
        print("Nice to meet you, \(person)!")
    }

    func ageInYears(_ years: Int) -> Int {
        return age + years
    }

}

// ----------------------------------------------------------------
// Declare joaquin as an instance of the Human class
let joaquin = Human(name: "Joaquin", age: 21, likesMusic: true)
joaquin.sayHello()
joaquin.fullHello()
print("Is \(joaquin.name) an adult?: \(joaquin.isAdult)")

/*
Note: The force unwrapping operator "!" can crash the program
if the value is "nil". In this case, it is safe to use it
since a value has been asigned.
*/
print("Does \(joaquin.name) like music?: \(joaquin.likesMusic!)")

let joaquinTwoYears = joaquin.ageInYears(2)
print("\(joaquin.name) will be \(joaquinTwoYears) years old in 2028")

print("\(joaquin.name) is from \(Human.planet)")
joaquin.greet(person: "Ramiro")

// ----------------------------------------------------------------
// Declare ramiro as an instance of the Human class
let ramiro = Human(name: "Ramiro", age: 17)
print("\nRamiro's age today: \(ramiro.age)")
ramiro.age = 22
print("Ramiro's age in 2031: \(ramiro.age)")
