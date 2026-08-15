# Comprehensive C++ Notes with Viva Questions

## 1. INTRODUCTION TO C++

### What is C++?
C++ is a general-purpose programming language created by Bjarne Stroustrup as an extension of the C language. It supports object-oriented programming, generic programming, and procedural programming paradigms.

### Key Features:
- **Object-Oriented**: Classes, objects, inheritance, polymorphism
- **Platform Independent**: Code can run on different platforms
- **High Performance**: Compiled to machine code
- **Memory Management**: Manual and automatic memory control
- **Rich Library**: Standard Template Library (STL)

### Basic Program Structure:
```cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    return 0;
}
```

### Viva Questions:
1. **Who created C++ and when?**
   - Bjarne Stroustrup in 1979 at Bell Labs

2. **What is the difference between C and C++?**
   - C++ supports OOP, templates, references, function overloading; C is procedural

3. **What does `#include <iostream>` do?**
   - Includes the input/output stream library for cin and cout

4. **What is `using namespace std`?**
   - Tells compiler to use standard namespace to avoid writing std:: before standard library elements

5. **What is the purpose of `main()` function?**
   - Entry point of every C++ program

---

## 2. DATA TYPES & VARIABLES

### Basic Data Types:
```cpp
int age = 25;                  // 4 bytes, integers
float price = 19.99;           // 4 bytes, single precision
double distance = 123.456;      // 8 bytes, double precision
char grade = 'A';              // 1 byte, single character
bool isPassed = true;          // 1 byte, true/false
```

### Modifiers:
```cpp
short int s = 10;              // 2 bytes
long int l = 100000;           // 4 or 8 bytes
unsigned int u = 50;           // Only positive values
```

### Variable Declaration & Initialization:
```cpp
int a;                         // Declaration
int b = 10;                    // Initialization
int c(20);                     // Constructor initialization (C++11)
int d{30};                     // Uniform initialization (C++11)
```

### Constants:
```cpp
const int MAX = 100;          // Cannot be modified
#define PI 3.14159             // Preprocessor directive
```

### Viva Questions:
1. **What is the difference between `float` and `double`?**
   - Float has 7 decimal digits precision, double has 15-16 decimal digits

2. **What is the size of `int` in C++?**
   - Typically 4 bytes (32 bits), but depends on system

3. **What is the difference between `#define` and `const`?**
   - `#define` is preprocessor (no type checking), `const` is compiler (type-safe)

4. **What is an unsigned integer?**
   - Can only store non-negative values (0 to 2^n-1)

5. **What happens if you declare a variable without initializing it?**
   - It contains garbage value (undefined behavior)

---

## 3. OPERATORS

### Arithmetic Operators:
```cpp
int a = 10, b = 3;
cout << a + b;   // 13 (Addition)
cout << a - b;   // 7  (Subtraction)
cout << a * b;   // 30 (Multiplication)
cout << a / b;   // 3  (Division - integer)
cout << a % b;   // 1  (Modulus - remainder)
```

### Relational Operators:
```cpp
a == b   // Equal to
a != b   // Not equal to
a > b    // Greater than
a < b    // Less than
a >= b   // Greater than or equal
a <= b   // Less than or equal
```

### Logical Operators:
```cpp
bool x = true, y = false;
x && y   // AND (false)
x || y   // OR (true)
!x       // NOT (false)
```

### Assignment Operators:
```cpp
int a = 10;
a += 5;  // a = a + 5 → 15
a -= 3;  // a = a - 3 → 12
a *= 2;  // a = a * 2 → 24
a /= 4;  // a = a / 4 → 6
a %= 3;  // a = a % 3 → 0
```

### Increment/Decrement:
```cpp
int a = 5;
a++;     // Post-increment (returns 5, then a becomes 6)
++a;     // Pre-increment (a becomes 6, returns 6)
a--;     // Post-decrement
--a;     // Pre-decrement
```

### Bitwise Operators:
```cpp
int a = 5, b = 3;  // 5 = 101, 3 = 011
a & b;   // AND → 001 (1)
a | b;   // OR  → 111 (7)
a ^ b;   // XOR → 110 (6)
~a;      // NOT → one's complement
a << 1;  // Left shift → 1010 (10)
a >> 1;  // Right shift → 010 (2)
```

### Ternary Operator:
```cpp
int max = (a > b) ? a : b;  // If a > b, return a, else b
```

### Viva Questions:
1. **What is the difference between `++a` and `a++`?**
   - `++a` increments first then returns, `a++` returns first then increments

2. **What is the result of `5 / 2` in C++?**
   - 2 (integer division truncates decimal)

3. **What is the modulus operator used for?**
   - To get remainder of division, works only with integers

4. **What is the difference between `=` and `==`?**
   - `=` is assignment, `==` is comparison

5. **What is short-circuit evaluation?**
   - In `&&`, if first is false, second is not evaluated; in `||`, if first is true, second is not evaluated

---

## 4. CONTROL STRUCTURES

### If-Else Statement:
```cpp
int age = 18;
if (age >= 18) {
    cout << "Adult";
} else if (age >= 13) {
    cout << "Teenager";
} else {
    cout << "Child";
}
```

### Switch Statement:
```cpp
int day = 3;
switch (day) {
    case 1: cout << "Monday"; break;
    case 2: cout << "Tuesday"; break;
    case 3: cout << "Wednesday"; break;
    default: cout << "Other day";
}
```

### For Loop:
```cpp
for (int i = 0; i < 5; i++) {
    cout << i << " ";
}
// Output: 0 1 2 3 4
```

### While Loop:
```cpp
int i = 0;
while (i < 5) {
    cout << i << " ";
    i++;
}
```

### Do-While Loop:
```cpp
int i = 0;
do {
    cout << i << " ";
    i++;
} while (i < 5);
// Executes at least once
```

### Break & Continue:
```cpp
for (int i = 0; i < 10; i++) {
    if (i == 5) break;     // Exit loop
    if (i == 3) continue;  // Skip iteration
    cout << i << " ";
}
// Output: 0 1 2 4
```

### Goto (Avoid using):
```cpp
int i = 0;
start:
cout << i << " ";
i++;
if (i < 5) goto start;
```

### Viva Questions:
1. **What is the difference between `while` and `do-while`?**
   - `while` checks condition first, `do-while` executes at least once

2. **When should you use `switch` instead of `if-else`?**
   - When comparing same variable against multiple constant values

3. **What does `break` do in a loop?**
   - Terminates the loop immediately

4. **What does `continue` do in a loop?**
   - Skips the current iteration and moves to next

5. **Why is `goto` generally avoided?**
   - Makes code hard to read and maintain (spaghetti code)

---

## 5. FUNCTIONS

### Function Declaration & Definition:
```cpp
// Function prototype
int add(int a, int b);

// Function definition
int add(int a, int b) {
    return a + b;
}

// Function call
int result = add(5, 3);
```

### Function with Default Parameters:
```cpp
void greet(string name = "Guest") {
    cout << "Hello, " << name;
}
greet();        // Hello, Guest
greet("John");  // Hello, John
```

### Pass by Value:
```cpp
void swap(int a, int b) {
    int temp = a;
    a = b;
    b = temp;
}
// Original values unchanged
```

### Pass by Reference:
```cpp
void swap(int &a, int &b) {
    int temp = a;
    a = b;
    b = temp;
}
// Original values changed
```

### Pass by Pointer:
```cpp
void swap(int *a, int *b) {
    int temp = *a;
    *a = *b;
    *b = temp;
}
// Original values changed
```

### Return by Reference:
```cpp
int& getElement(int arr[], int index) {
    return arr[index];
}
```

### Inline Functions:
```cpp
inline int square(int x) {
    return x * x;
}
// Compiler replaces function call with code
```

### Recursive Function:
```cpp
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
```

### Function Overloading:
```cpp
int add(int a, int b) { return a + b; }
double add(double a, double b) { return a + b; }
string add(string a, string b) { return a + b; }
```

### Lambda Functions (C++11):
```cpp
auto add = [](int a, int b) { return a + b; };
cout << add(5, 3);  // 8
```

### Viva Questions:
1. **What is the difference between pass by value and pass by reference?**
   - Pass by value creates copy, pass by reference modifies original

2. **What is function overloading?**
   - Multiple functions with same name but different parameters

3. **What is a recursive function?**
   - Function that calls itself

4. **What is an inline function?**
   - Function expanded at call site to avoid overhead

5. **What is the difference between `*` and `&` in function parameters?**
   - `*` is pointer (pass by pointer), `&` is reference (pass by reference)

---

## 6. ARRAYS

### One-Dimensional Array:
```cpp
int arr[5] = {10, 20, 30, 40, 50};
int arr2[] = {1, 2, 3, 4, 5};  // Size auto-determined
int arr3[5];                   // Uninitialized

// Access elements
cout << arr[0];  // 10
cout << arr[4];  // 50
```

### Array Traversal:
```cpp
for (int i = 0; i < 5; i++) {
    cout << arr[i] << " ";
}
```

### Two-Dimensional Array:
```cpp
int matrix[3][3] = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};
cout << matrix[1][2];  // 6
```

### Array as Function Parameter:
```cpp
void printArray(int arr[], int size) {
    for (int i = 0; i < size; i++) {
        cout << arr[i] << " ";
    }
}
```

### Viva Questions:
1. **What is the index of the first element in an array?**
   - 0 (zero-based indexing)

2. **What happens if you access an array index out of bounds?**
   - Undefined behavior (may crash or give garbage value)

3. **How do you find the size of an array?**
   - `sizeof(arr) / sizeof(arr[0])` or pass size as parameter

4. **What is the difference between `arr` and `&arr[0]`?**
   - Both give the address of first element

5. **Can you change the size of an array after declaration?**
   - No, arrays have fixed size (use vectors for dynamic size)

---

## 7. STRINGS

### C-Style Strings:
```cpp
char str1[] = "Hello";
char str2[6] = {'H', 'e', 'l', 'l', 'o', '\0'};
```

### C++ String Class:
```cpp
#include <string>
string s1 = "Hello";
string s2 = "World";
string s3 = s1 + " " + s2;  // Concatenation
```

### String Operations:
```cpp
string s = "Hello World";
cout << s.length();        // 11
cout << s.size();          // 11
cout << s[0];              // 'H'
s[0] = 'h';                // Modify character
cout << s.substr(0, 5);    // "Hello"
cout << s.find("World");   // 6
cout << s.erase(5, 1);     // Remove character
```

### String Input:
```cpp
string name;
cin >> name;           // Reads until space
getline(cin, name);    // Reads entire line
```

### Viva Questions:
1. **What is the difference between C-style strings and C++ strings?**
   - C-style are char arrays with null terminator, C++ strings are objects with methods

2. **What is the null terminator?**
   - `\0` character that marks end of C-style string

3. **How do you concatenate strings in C++?**
   - Using `+` operator or `append()` method

4. **What does `substr()` do?**
   - Returns a substring from specified position and length

5. **Why use `getline()` instead of `cin >>` for strings?**
   - `cin >>` stops at whitespace, `getline()` reads entire line

---

## 8. POINTERS

### Pointer Basics:
```cpp
int a = 10;
int *ptr = &a;  // ptr stores address of a

cout << a;      // 10 (value)
cout << &a;     // 0x7ffee... (address)
cout << ptr;    // 0x7ffee... (address)
cout << *ptr;   // 10 (dereferenced value)
```

### Pointer Arithmetic:
```cpp
int arr[] = {10, 20, 30, 40, 50};
int *ptr = arr;
cout << *ptr;       // 10
cout << *(ptr + 1); // 20
ptr++;              // Move to next element
cout << *ptr;       // 20
```

### Pointers and Arrays:
```cpp
int arr[] = {1, 2, 3, 4, 5};
int *ptr = arr;
for (int i = 0; i < 5; i++) {
    cout << *(ptr + i) << " ";
}
```

### Null Pointer:
```cpp
int *ptr = nullptr;  // C++11
int *ptr2 = NULL;    // Old style
```

### Pointer to Pointer:
```cpp
int a = 10;
int *ptr = &a;
int **ptr2 = &ptr;
cout << **ptr2;  // 10
```

### Function Pointers:
```cpp
int add(int a, int b) { return a + b; }
int (*funcPtr)(int, int) = add;
cout << funcPtr(5, 3);  // 8
```

### Void Pointer:
```cpp
void *ptr;
int a = 10;
ptr = &a;
cout << *(int*)ptr;  // Type casting required
```

### Viva Questions:
1. **What is a pointer?**
   - Variable that stores memory address of another variable

2. **What is the difference between `*ptr` and `ptr`?**
   - `ptr` is address, `*ptr` is value at that address

3. **What is a null pointer?**
   - Pointer that doesn't point to any valid memory location

4. **What is pointer arithmetic?**
   - Performing arithmetic operations on pointer addresses

5. **What is a dangling pointer?**
   - Pointer pointing to memory that has been freed or deallocated

---

## 9. REFERENCES

### Reference Basics:
```cpp
int a = 10;
int &ref = a;  // ref is alias for a

ref = 20;      // a becomes 20
cout << a;     // 20
```

### Reference vs Pointer:
```cpp
int a = 10;
int *ptr = &a;   // Pointer (can be null, can be reassigned)
int &ref = a;    // Reference (must be initialized, cannot be reassigned)
```

### Reference as Function Parameter:
```cpp
void swap(int &a, int &b) {
    int temp = a;
    a = b;
    b = temp;
}
```

### Returning Reference:
```cpp
int& getElement(int arr[], int index) {
    return arr[index];
}
```

### Const Reference:
```cpp
void print(const string &s) {
    cout << s;  // Cannot modify s
}
```

### Viva Questions:
1. **What is a reference?**
   - Alias for an existing variable

2. **What is the difference between reference and pointer?**
   - Reference must be initialized, cannot be null, cannot be reassigned; pointer can

3. **Can a reference be null?**
   - No, references must refer to valid objects

4. **What is a const reference?**
   - Reference that cannot modify the original value

5. **Why use reference instead of pointer?**
   - Safer, cleaner syntax, no null checks needed

---

## 10. OBJECT-ORIENTED PROGRAMMING

### Class Definition:
```cpp
class Student {
private:
    string name;
    int age;

public:
    // Constructor
    Student(string n, int a) {
        name = n;
        age = a;
    }

    // Method
    void display() {
        cout << "Name: " << name << ", Age: " << age;
    }

    // Getter
    string getName() { return name; }

    // Setter
    void setAge(int a) { age = a; }
};
```

### Creating Objects:
```cpp
Student s1("John", 20);
Student s2 = Student("Jane", 22);
Student *s3 = new Student("Bob", 21);
```

### Accessing Members:
```cpp
s1.display();
s2.setAge(23);
s3->display();
delete s3;  // Free memory
```

### Encapsulation:
```cpp
class BankAccount {
private:
    double balance;

public:
    void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    double getBalance() {
        return balance;
    }
};
```

### Viva Questions:
1. **What is a class?**
   - Blueprint/template for creating objects

2. **What is an object?**
   - Instance of a class with actual values

3. **What is encapsulation?**
   - Bundling data and methods together, hiding internal details

4. **What is the difference between `public` and `private`?**
   - `public` accessible from anywhere, `private` only within class

5. **What is a constructor?**
   - Special method called automatically when object is created

---

## 11. CONSTRUCTORS & DESTRUCTORS

### Default Constructor:
```cpp
class Student {
public:
    Student() {
        cout << "Constructor called";
    }
};
```

### Parameterized Constructor:
```cpp
class Student {
private:
    string name;
public:
    Student(string n) {
        name = n;
    }
};
```

### Copy Constructor:
```cpp
class Student {
private:
    string name;
public:
    Student(const Student &s) {
        name = s.name;
    }
};
```

### Constructor Initialization List:
```cpp
class Student {
private:
    string name;
    int age;
public:
    Student(string n, int a) : name(n), age(a) {
        // Body
    }
};
```

### Destructor:
```cpp
class Student {
public:
    ~Student() {
        cout << "Destructor called";
    }
};
```

### Viva Questions:
1. **What is a constructor?**
   - Special member function initialized when object is created

2. **What is a destructor?**
   - Special member function called when object is destroyed

3. **When is destructor called?**
   - When object goes out of scope or delete is called

4. **What is a copy constructor?**
   - Constructor that creates object by copying another object

5. **Can constructor be virtual?**
   - No, constructors cannot be virtual

---

## 12. INHERITANCE

### Single Inheritance:
```cpp
class Animal {
public:
    void eat() { cout << "Eating"; }
};

class Dog : public Animal {
public:
    void bark() { cout << "Barking"; }
};

Dog d;
d.eat();   // Inherited
d.bark();  // Own method
```

### Multiple Inheritance:
```cpp
class A {
public:
    void showA() { cout << "A"; }
};

class B {
public:
    void showB() { cout << "B"; }
};

class C : public A, public B {
public:
    void showC() { cout << "C"; }
};
```

### Multilevel Inheritance:
```cpp
class Animal {
public:
    void eat() { cout << "Eating"; }
};

class Mammal : public Animal {
public:
    void walk() { cout << "Walking"; }
};

class Dog : public Mammal {
public:
    void bark() { cout << "Barking"; }
};
```

### Protected Access Specifier:
```cpp
class Base {
protected:
    int value;
};

class Derived : public Base {
public:
    void setValue(int v) { value = v; }  // Can access protected
};
```

### Viva Questions:
1. **What is inheritance?**
   - Mechanism where new class derives properties from existing class

2. **What is the difference between public, private, and protected inheritance?**
   - Public: public stays public; Private: all become private; Protected: public becomes protected

3. **What is multiple inheritance?**
   - Class inheriting from multiple base classes

4. **What is the diamond problem?**
   - Ambiguity when class inherits from two classes that inherit from same base

5. **How do you resolve diamond problem?**
   - Using virtual inheritance

---

## 13. POLYMORPHISM

### Compile-Time Polymorphism (Function Overloading):
```cpp
class Print {
public:
    void show(int i) { cout << "Int: " << i; }
    void show(double d) { cout << "Double: " << d; }
    void show(string s) { cout << "String: " << s; }
};
```

### Operator Overloading:
```cpp
class Complex {
private:
    int real, imag;
public:
    Complex(int r, int i) : real(r), imag(i) {}

    Complex operator + (Complex &c) {
        return Complex(real + c.real, imag + c.imag);
    }
};

Complex c1(3, 4), c2(5, 6);
Complex c3 = c1 + c2;
```

### Runtime Polymorphism (Virtual Functions):
```cpp
class Animal {
public:
    virtual void sound() {
        cout << "Animal sound";
    }
};

class Dog : public Animal {
public:
    void sound() override {
        cout << "Bark";
    }
};

Animal *a = new Dog();
a->sound();  // "Bark" (runtime polymorphism)
```

### Pure Virtual Function (Abstract Class):
```cpp
class Shape {
public:
    virtual void draw() = 0;  // Pure virtual
};

class Circle : public Shape {
public:
    void draw() override {
        cout << "Drawing circle";
    }
};
```

### Viva Questions:
1. **What is polymorphism?**
   - Same function behaving differently based on object

2. **What is the difference between compile-time and runtime polymorphism?**
   - Compile-time: function/operator overloading; Runtime: virtual functions

3. **What is a virtual function?**
   - Function that can be overridden in derived class

4. **What is a pure virtual function?**
   - Virtual function with no implementation, makes class abstract

5. **What is function overriding?**
   - Derived class providing specific implementation of base class function

---

## 14. ABSTRACTION

### Abstract Class:
```cpp
class Vehicle {
public:
    virtual void start() = 0;  // Pure virtual
    virtual void stop() = 0;
};

class Car : public Vehicle {
public:
    void start() { cout << "Car started"; }
    void stop() { cout << "Car stopped"; }
};
```

### Interfaces (Pure Abstract Class):
```cpp
class IShape {
public:
    virtual double area() = 0;
    virtual double perimeter() = 0;
    virtual ~IShape() {}  // Virtual destructor
};
```

### Data Abstraction:
```cpp
class Rectangle {
private:
    double length, width;

public:
    Rectangle(double l, double w) : length(l), width(w) {}

    double area() {
        return length * width;  // Hides calculation details
    }
};
```

### Viva Questions:
1. **What is abstraction?**
   - Hiding implementation details and showing only functionality

2. **What is an abstract class?**
   - Class with at least one pure virtual function, cannot be instantiated

3. **Can abstract class have constructors?**
   - Yes, abstract classes can have constructors

4. **What is the difference between abstract class and interface?**
   - Abstract class can have implementation, interface (in C++) is pure abstract class

5. **Why use abstraction?**
   - Reduces complexity, increases security, improves code maintainability

---

## 15. ENCAPSULATION

### Private Data Members:
```cpp
class BankAccount {
private:
    string accountNumber;
    double balance;

public:
    BankAccount(string acc, double bal) {
        accountNumber = acc;
        balance = bal;
    }

    void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    double getBalance() {
        return balance;
    }
};
```

### Getters and Setters:
```cpp
class Person {
private:
    string name;
    int age;

public:
    string getName() { return name; }
    void setName(string n) { name = n; }

    int getAge() { return age; }
    void setAge(int a) {
        if (a > 0) age = a;
    }
};
```

### Viva Questions:
1. **What is encapsulation?**
   - Bundling data and methods together, hiding internal state

2. **Why use getters and setters?**
   - To control access to private members, add validation

3. **What is data hiding?**
   - Making data members private to prevent direct access

4. **What are the benefits of encapsulation?**
   - Data protection, flexibility, maintainability

5. **Can encapsulation be achieved in C?**
   - Not directly, but can use structs and separate files

---

## 16. FRIEND FUNCTIONS & CLASSES

### Friend Function:
```cpp
class Box {
private:
    int width;

public:
    Box(int w) : width(w) {}

    friend void showWidth(Box &b);  // Friend declaration
};

void showWidth(Box &b) {
    cout << b.width;  // Can access private member
}
```

### Friend Class:
```cpp
class A {
private:
    int value;

public:
    A(int v) : value(v) {}
    friend class B;  // Friend class declaration
};

class B {
public:
    void showA(A &a) {
        cout << a.value;  // Can access private members of A
    }
};
```

### Viva Questions:
1. **What is a friend function?**
   - Function that can access private and protected members of class

2. **What is a friend class?**
   - Class whose all member functions can access private members of another class

3. **Why use friend functions?**
   - When function needs access to private members of multiple classes

4. **Can friend function be member function?**
   - No, friend function is not a member function

5. **Is friendship inherited?**
   - No, friendship is not inherited

---

## 17. STATIC MEMBERS

### Static Data Member:
```cpp
class Counter {
private:
    static int count;  // Shared by all objects

public:
    Counter() {
        count++;
    }

    static int getCount() {
        return count;
    }
};

int Counter::count = 0;  // Initialize outside class
```

### Static Member Function:
```cpp
class Math {
public:
    static int add(int a, int b) {
        return a + b;
    }
};

// Call without object
int result = Math::add(5, 3);
```

### Viva Questions:
1. **What is a static member?**
   - Member shared by all objects of class

2. **When is static member initialized?**
   - Before main() function, only once

3. **Can static member function access non-static members?**
   - No, static functions can only access static members

4. **What is the difference between static and non-static members?**
   - Static: one copy shared by all; Non-static: each object has its own copy

5. **How do you access static member?**
   - Using class name: `ClassName::staticMember`

---

## 18. TEMPLATES

### Function Template:
```cpp
template <typename T>
T add(T a, T b) {
    return a + b;
}

cout << add(5, 3);        // 8 (int)
cout << add(5.5, 3.2);    // 8.7 (double)
cout << add("Hello", "World");  // HelloWorld (string)
```

### Class Template:
```cpp
template <typename T>
class Stack {
private:
    T *arr;
    int top;
    int capacity;

public:
    Stack(int size) {
        arr = new T[size];
        capacity = size;
        top = -1;
    }

    void push(T value) {
        arr[++top] = value;
    }

    T pop() {
        return arr[top--];
    }
};

Stack<int> intStack(5);
Stack<string> stringStack(5);
```

### Template with Multiple Parameters:
```cpp
template <typename T, typename U>
class Pair {
private:
    T first;
    U second;

public:
    Pair(T f, U s) : first(f), second(s) {}
    void display() {
        cout << first << ", " << second;
    }
};
```

### Template Specialization:
```cpp
template <>
class Stack<bool> {
    // Specialized implementation for bool
};
```

### Viva Questions:
1. **What is a template?**
   - Blueprint for creating generic functions and classes

2. **What is the advantage of templates?**
   - Code reuse, type safety, no code duplication

3. **What is the difference between typename and class in template?**
   - No difference, both are interchangeable

4. **What is template specialization?**
   - Providing specific implementation for particular type

5. **Can templates have default parameters?**
   - Yes, in C++11 and later

---

## 19. EXCEPTION HANDLING

### Basic Exception Handling:
```cpp
try {
    int divisor = 0;
    if (divisor == 0) {
        throw "Division by zero";
    }
    int result = 10 / divisor;
} catch (const char *msg) {
    cout << "Error: " << msg;
}
```

### Standard Exceptions:
```cpp
#include <stdexcept>

try {
    throw std::runtime_error("Something went wrong");
} catch (const std::exception &e) {
    cout << e.what();
}
```

### Multiple Catch Blocks:
```cpp
try {
    throw 20;
} catch (int e) {
    cout << "Integer exception: " << e;
} catch (char e) {
    cout << "Character exception: " << e;
} catch (...) {
    cout << "Default exception";
}
```

### Custom Exception:
```cpp
class MyException : public exception {
public:
    const char* what() const noexcept override {
        return "My custom exception";
    }
};

try {
    throw MyException();
} catch (MyException &e) {
    cout << e.what();
}
```

### No-Except Specification:
```cpp
void myFunction() noexcept {
    // Function that doesn't throw exceptions
}
```

### Viva Questions:
1. **What is exception handling?**
   - Mechanism to handle runtime errors gracefully

2. **What are the keywords used in exception handling?**
   - try, catch, throw

3. **What is the purpose of catch(...) block?**
   - Catches all types of exceptions

4. **What is the difference between error and exception?**
   - Error: serious problem (out of memory); Exception: recoverable condition

5. **Can constructors throw exceptions?**
   - Yes, constructors can throw exceptions

---

## 20. FILE HANDLING

### Writing to File:
```cpp
#include <fstream>

ofstream outFile("example.txt");
if (outFile.is_open()) {
    outFile << "Hello, File!" << endl;
    outFile << "This is a test." << endl;
    outFile.close();
}
```

### Reading from File:
```cpp
ifstream inFile("example.txt");
if (inFile.is_open()) {
    string line;
    while (getline(inFile, line)) {
        cout << line << endl;
    }
    inFile.close();
}
```

### Read and Write (fstream):
```cpp
fstream file("data.txt", ios::in | ios::out);
if (file.is_open()) {
    file << "Writing to file" << endl;
    file.seekg(0);  // Move to beginning
    string line;
    getline(file, line);
    cout << line;
    file.close();
}
```

### File Modes:
```cpp
ios::in     // Open for reading
ios::out    // Open for writing
ios::app    // Append mode
ios::ate    // Seek to end when opened
ios::binary // Binary mode
ios::trunc  // Truncate file if exists
```

### Binary File Operations:
```cpp
struct Student {
    char name[50];
    int age;
};

Student s = {"John", 20};
ofstream outFile("students.dat", ios::binary);
outFile.write((char*)&s, sizeof(s));
outFile.close();

Student s2;
ifstream inFile("students.dat", ios::binary);
inFile.read((char*)&s2, sizeof(s2));
inFile.close();
```

### Viva Questions:
1. **What header file is needed for file operations?**
   - `<fstream>`

2. **What is the difference between `ifstream`, `ofstream`, and `fstream`?**
   - `ifstream`: input only, `ofstream`: output only, `fstream`: both

3. **What is `ios::app` mode?**
   - Append mode - adds data to end of file

4. **How do you check if file opened successfully?**
   - Using `is_open()` method

5. **What is the difference between text and binary file mode?**
   - Text: human-readable, Binary: raw data, faster for structured data

---

## 21. STANDARD TEMPLATE LIBRARY (STL)

### Vectors:
```cpp
#include <vector>

vector<int> nums = {1, 2, 3, 4, 5};
nums.push_back(6);        // Add element
nums.pop_back();          // Remove last
nums.size();              // 5
nums[2];                  // 3
nums.at(2);               // 3 (with bounds check)
nums.clear();             // Remove all
```

### Lists:
```cpp
#include <list>

list<int> myList = {1, 2, 3};
myList.push_front(0);     // Add at front
myList.push_back(4);      // Add at back
myList.pop_front();       // Remove from front
```

### Maps:
```cpp
#include <map>

map<string, int> ages;
ages["John"] = 25;
ages["Jane"] = 30;
ages.insert({"Bob", 22});
cout << ages["John"];     // 25
```

### Sets:
```cpp
#include <set>

set<int> mySet = {1, 2, 3, 2, 1};  // Stores unique only
mySet.insert(4);
mySet.erase(2);
```

### Stack:
```cpp
#include <stack>

stack<int> s;
s.push(10);
s.push(20);
cout << s.top();  // 20
s.pop();
cout << s.empty(); // false
```

### Queue:
```cpp
#include <queue>

queue<int> q;
q.push(10);
q.push(20);
cout << q.front(); // 10
q.pop();
cout << q.back();  // 20
```

### Iterators:
```cpp
vector<int> nums = {1, 2, 3, 4, 5};
for (auto it = nums.begin(); it != nums.end(); it++) {
    cout << *it << " ";
}

// Range-based for loop (C++11)
for (int num : nums) {
    cout << num << " ";
}
```

### Algorithms:
```cpp
#include <algorithm>

vector<int> nums = {5, 2, 8, 1, 9};
sort(nums.begin(), nums.end());           // Sort
reverse(nums.begin(), nums.end());        // Reverse
auto it = find(nums.begin(), nums.end(), 8); // Find
int count = count_if(nums.begin(), nums.end(), [](int n){ return n > 5; }); // Count
```

### Viva Questions:
1. **What is STL?**
   - Collection of template classes and functions providing common data structures and algorithms

2. **What is the difference between vector and array?**
   - Vector is dynamic, can resize; array is fixed size

3. **What is the difference between vector and list?**
   - Vector: contiguous memory, random access; List: non-contiguous, sequential access

4. **What is a map?**
   - Container that stores key-value pairs with unique keys

5. **What is an iterator?**
   - Object that allows traversal through container elements

---

## 22. SMART POINTERS (C++11)

### Unique Pointer:
```cpp
#include <memory>

unique_ptr<int> ptr1(new int(10));
unique_ptr<int> ptr2 = make_unique<int>(20);  // C++14
cout << *ptr1;  // 10
// ptr1 = ptr2;  // Error: cannot copy
unique_ptr<int> ptr3 = move(ptr1);  // Transfer ownership
```

### Shared Pointer:
```cpp
shared_ptr<int> ptr1(new int(10));
shared_ptr<int> ptr2 = ptr1;  // Both point to same data
cout << ptr1.use_count();  // 2
```

### Weak Pointer:
```cpp
weak_ptr<int> weakPtr;
{
    shared_ptr<int> sharedPtr(new int(10));
    weakPtr = sharedPtr;
}
// sharedPtr destroyed, weakPtr expired
if (weakPtr.expired()) {
    cout << "Pointer expired";
}
```

### Viva Questions:
1. **What are smart pointers?**
   - Objects that automatically manage memory using RAII

2. **What is unique_ptr?**
   - Smart pointer with exclusive ownership, cannot be copied

3. **What is shared_ptr?**
   - Smart pointer with shared ownership, uses reference counting

4. **What is weak_ptr?**
   - Smart pointer that doesn't affect reference count, prevents circular references

5. **What is RAII?**
   - Resource Acquisition Is Initialization - resource management tied to object lifetime

---

## 23. MOVE SEMANTICS (C++11)

### Move Constructor:
```cpp
class MyString {
private:
    char *data;
    size_t size;

public:
    // Move constructor
    MyString(MyString &&other) noexcept : data(other.data), size(other.size) {
        other.data = nullptr;
        other.size = 0;
    }
};
```

### Move Assignment:
```cpp
MyString& operator=(MyString &&other) noexcept {
    if (this != &other) {
        delete[] data;
        data = other.data;
        size = other.size;
        other.data = nullptr;
        other.size = 0;
    }
    return *this;
}
```

### std::move:
```cpp
vector<int> v1 = {1, 2, 3};
vector<int> v2 = std::move(v1);  // v1 is now empty
```

### Viva Questions:
1. **What is move semantics?**
   - Transferring resources from one object to another instead of copying

2. **What is the difference between copy and move?**
   - Copy: creates new copy; Move: transfers ownership, leaves source in valid but unspecified state

3. **What is std::move?**
   - Cast that converts value to rvalue reference, enabling move

4. **When is move constructor called?**
   - When initializing with rvalue or using std::move

5. **What is the benefit of move semantics?**
   - Improved performance by avoiding unnecessary copies

---

## 24. LAMBDA FUNCTIONS (C++11)

### Basic Lambda:
```cpp
auto add = [](int a, int b) { return a + b; };
cout << add(5, 3);  // 8
```

### Lambda with Capture:
```cpp
int x = 10;
auto addX = [x](int a) { return a + x; };  // Capture by value
cout << addX(5);  // 15

int y = 20;
auto addY = [&y](int a) { return a + y; };  // Capture by reference
y = 30;
cout << addY(5);  // 35
```

### Lambda with Mutable:
```cpp
int count = 0;
auto increment = [count]() mutable {
    count++;
    return count;
};
```

### Lambda in Algorithms:
```cpp
vector<int> nums = {1, 2, 3, 4, 5};
for_each(nums.begin(), nums.end(), [](int &n) { n *= 2; });
// nums = {2, 4, 6, 8, 10}
```

### Viva Questions:
1. **What is a lambda function?**
   - Anonymous function that can be defined inline

2. **What is capture list in lambda?**
   - Specifies which variables from outer scope are available in lambda

3. **What is the difference between capture by value and reference?**
   - Value: copy of variable; Reference: access to original variable

4. **What does mutable do in lambda?**
   - Allows modification of captured-by-value variables

5. **When would you use lambda functions?**
   - For short, one-time functions, especially with algorithms

---

## 25. CONST & VOLATILE

### Const Variables:
```cpp
const int MAX = 100;
const int *ptr = &MAX;  // Pointer to const
int *const ptr2 = &MAX; // Const pointer
```

### Const Member Functions:
```cpp
class MyClass {
private:
    int value;

public:
    int getValue() const {  // Cannot modify member variables
        return value;
    }
};
```

### Const Parameters:
```cpp
void print(const string &s) {
    cout << s;  // Cannot modify s
}
```

### Volatile:
```cpp
volatile int flag = 0;  // Can be modified externally
while (flag == 0) {
    // Wait for flag to change
}
```

### Viva Questions:
1. **What does const keyword do?**
   - Makes value unmodifiable after initialization

2. **What is a const member function?**
   - Function that promises not to modify object's state

3. **What is volatile keyword?**
   - Tells compiler that variable can change unexpectedly (hardware, threads)

4. **What is the difference between const and volatile?**
   - const: cannot change; volatile: can change unexpectedly

5. **Can a variable be both const and volatile?**
   - Yes, means value cannot be changed by program but can change by external factors

---

## 26. TYPE CASTING

### Static Cast:
```cpp
double d = 3.14;
int i = static_cast<int>(d);  // 3

class Base {};
class Derived : public Base {};
Derived d;
Base &b = static_cast<Base&>(d);
```

### Dynamic Cast:
```cpp
class Base { virtual void foo() {} };
class Derived : public Base {};

Base *b = new Derived();
Derived *d = dynamic_cast<Derived*>(b);
if (d) {
    // Cast successful
}
```

### Const Cast:
```cpp
const int ci = 10;
int &ri = const_cast<int&>(ci);
ri = 20;  // Undefined behavior if ci was originally const
```

### Reinterpret Cast:
```cpp
int i = 65;
char *c = reinterpret_cast<char*>(&i);
cout << *c;  // 'A'
```

### C-Style Cast (Avoid):
```cpp
int i = 10;
double d = (double)i;  // Old style, not recommended
```

### Viva Questions:
1. **What is type casting?**
   - Converting one data type to another

2. **What is static_cast?**
   - Compile-time cast for related types

3. **What is dynamic_cast?**
   - Runtime cast for polymorphic types, returns nullptr if fails

4. **What is const_cast?**
   - Adds or removes const qualifier

5. **Why avoid C-style casts?**
   - Less type-safe, doesn't indicate intent clearly

---

## 27. PREPROCESSOR DIRECTIVES

### #include:
```cpp
#include <iostream>   // System header
#include "myheader.h" // User header
```

### #define:
```cpp
#define PI 3.14159
#define MAX(a, b) ((a) > (b) ? (a) : (b))
cout << MAX(5, 3);  // 5
```

### #ifdef, #ifndef, #endif:
```cpp
#define DEBUG
#ifdef DEBUG
    cout << "Debug mode";
#endif

#ifndef VERSION
    #define VERSION 1.0
#endif
```

### #pragma:
```cpp
#pragma once  // Include guard alternative
#pragma warning(disable: 4996)
```

### Viva Questions:
1. **What is preprocessor?**
   - Program that processes source code before compilation

2. **What is the difference between `#include <>` and `#include ""`?**
   - `<>`: system directories, `""`: current directory first

3. **What is a macro?**
   - Name replaced by preprocessor with defined value/code

4. **What is #pragma once?**
   - Alternative to include guards to prevent multiple inclusion

5. **What is the difference between #define and const?**
   - #define: preprocessor, no type checking; const: compiler, type-safe

---

## 28. NAMESPACES

### Creating Namespace:
```cpp
namespace MyNamespace {
    int value = 10;
    void display() {
        cout << "Value: " << value;
    }
}
```

### Using Namespace:
```cpp
using namespace MyNamespace;
cout << value;      // 10
display();          // Works
```

### Using Specific Member:
```cpp
using MyNamespace::value;
cout << value;      // 10
// display();       // Error: not imported
```

### Scope Resolution:
```cpp
cout << MyNamespace::value;  // 10
MyNamespace::display();
```

### Nested Namespaces:
```cpp
namespace Outer {
    namespace Inner {
        int x = 5;
    }
}
cout << Outer::Inner::x;  // 5
```

### Viva Questions:
1. **What is a namespace?**
   - Logical grouping of identifiers to avoid name conflicts

2. **What is the purpose of using namespace std?**
   - Avoid typing std:: before standard library elements

3. **What is the scope resolution operator (::)?**
   - Used to access members of namespace or class

4. **Can namespaces be nested?**
   - Yes, namespaces can be nested within each other

5. **What is an unnamed namespace?**
   - Namespace without name, members have internal linkage

---

## 29. MULTITHREADING (C++11)

### Creating Thread:
```cpp
#include <thread>

void task() {
    cout << "Thread running";
}

int main() {
    thread t(task);
    t.join();  // Wait for thread to finish
    return 0;
}
```

### Thread with Arguments:
```cpp
void print(int id, string name) {
    cout << id << ": " << name;
}

thread t(print, 1, "John");
t.join();
```

### Mutex:
```cpp
#include <mutex>

mutex mtx;
int counter = 0;

void increment() {
    lock_guard<mutex> lock(mtx);
    counter++;
}
```

### Condition Variable:
```cpp
#include <condition_variable>

mutex mtx;
condition_variable cv;
bool ready = false;

void worker() {
    unique_lock<mutex> lock(mtx);
    cv.wait(lock, []{ return ready; });
    // Process
}
```

### Viva Questions:
1. **What is a thread?**
   - Smallest unit of execution that can run concurrently

2. **What is the difference between join() and detach()?**
   - join(): wait for thread to finish; detach(): run independently

3. **What is a mutex?**
   - Synchronization primitive to protect shared data

4. **What is a condition variable?**
   - Synchronization primitive for waiting for condition to become true

5. **What is a race condition?**
   - Undesired result when multiple threads access shared data unsafely

---

## 30. MISCELLANEOUS TOPICS

### Union:
```cpp
union Data {
    int i;
    float f;
    char str[20];
};

Data data;
data.i = 10;
cout << data.i;  // 10
data.f = 3.14;
cout << data.f;  // 3.14
```

### Enum:
```cpp
enum Color { RED, GREEN, BLUE };
Color c = RED;

enum class Day { MON, TUE, WED };  // Scoped enum (C++11)
Day d = Day::MON;
```

### Struct vs Class:
```cpp
struct Point {
    int x, y;  // Public by default
};

class Point2 {
    int x, y;  // Private by default
};
```

### Typedef vs Using:
```cpp
typedef int* IntPtr;
using IntPtr = int*;  // C++11 style

typedef vector<int> IntVector;
using IntVector = vector<int>;
```

### Auto Keyword (C++11):
```cpp
auto i = 10;              // int
auto d = 3.14;            // double
auto s = string("Hello"); // string
```

### decltype (C++11):
```cpp
int x = 5;
decltype(x) y = 10;  // y is int
```

### Viva Questions:
1. **What is the difference between struct and class?**
   - struct: public by default; class: private by default

2. **What is a union?**
   - Special type where all members share same memory location

3. **What is the difference between enum and enum class?**
   - enum class is scoped, doesn't pollute namespace

4. **What is auto keyword?**
   - Type deduction - compiler determines type from initializer

5. **What is decltype?**
   - Returns type of expression without evaluating it

---

## SUMMARY OF KEY CONCEPTS

### OOP Principles:
1. **Encapsulation**: Data hiding, bundling data and methods
2. **Inheritance**: Deriving new classes from existing ones
3. **Polymorphism**: Same interface, different implementations
4. **Abstraction**: Hiding implementation details

### Memory Management:
- Stack: Automatic, local variables
- Heap: Dynamic, manual allocation (new/delete)
- Smart pointers: Automatic memory management

### Best Practices:
- Use const when value shouldn't change
- Prefer references over pointers when possible
- Use RAII for resource management
- Prefer smart pointers over raw pointers
- Use exceptions for error handling
- Follow naming conventions

---

This comprehensive guide covers all major C++ topics with detailed explanations and viva questions for each section.
