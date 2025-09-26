/*
 CMPU 2016 Object-Oriented Programming
 TU857-2
 2024-25, Semester 1: Python with Sunder Ali Khowaja
 SunderAli.Khowaja@tudublin.ie

 C Language Cheat Sheet
 This C file contains an overview of all the concepts that 
 you have encountered in year 1 as part of your programming
 module and that are relevant prerequisites for your year 2
 learning of OOP. In the brightspace module you also find
 a quiz for self-assessment of your proficiency of these
 concepts.
*/


#include <stdio.h>


// --- First hello world programme
/*This code is like saying "Hello!" to the computer. 
It's the first thing you usually learn. 
It tells the computer to show "Hello, World!" on the screen.*/

int main() {
    printf("Hello, World!\n");
    return 0;
}


// --- variables and data types
/*Imagine boxes to hold different things. Here, we put numbers, 
like your age, in a box called "age." 
And we can have boxes for decimal numbers (like 98.6 for temperature) 
and letters (like 'A' for grade).*/
int main() {
    int age = 25;
    float temperature = 98.6;
    char grade = 'A';
    
    printf("Age: %d\n", age);
    printf("Temperature: %.2f\n", temperature);
    printf("Grade: %c\n", grade);
    
    return 0;
}


// --- basic input and output
/*You can talk to the computer! Here, you can type in a number, 
and the computer will listen and show it back to you.*/
int main() {
    int num;
    printf("Enter a number: ");
    scanf("%d", &num);
    printf("You entered: %d\n", num);
    return 0;
}


// conditional statements
/*Think of making decisions. 
If something is true, like a number is positive, the computer does one thing. 
If not, it does another thing. It's like choosing a path based on what's true.*/
int main() {
    int num;
    printf("Enter a number: ");
    scanf("%d", &num);
    
    if (num > 0) {
        printf("Positive number\n");
    } else if (num < 0) {
        printf("Negative number\n");
    } else {
        printf("Zero\n");
    }
    
    return 0;
}

// --- loops: for and while
/*Loops are like repeating tasks. 
"For" loops do something a certain number of times. 
"While" loops keep doing something as long as a condition is true. 
It's like doing a task over and over.*/
int main() {
    // For loop
    for (int i = 1; i <= 5; i++) {
        printf("%d ", i);
    }
    
    // While loop
    int count = 0;
    while (count < 3) {
        printf("Hello ");
        count++;
    }
    
    return 0;
}



// --- arrays
/*Imagine having many things in a row, like a row of boxes. 
Each box has a number inside. 
You can use a number to find the right box and see what's inside.*/
int main() {
    int numbers[5] = {1, 2, 3, 4, 5};
    
    for (int i = 0; i < 5; i++) {
        printf("%d ", numbers[i]);
    }
    
    return 0;
}


// functions
/*Functions are like helpers. 
You give them a job to do (like adding numbers), and they give you back a result. 
It's like asking a friend for help, and they give you an answer.*/

// Function declaration
int add(int a, int b);

int main() {
    int result = add(10, 5);
    printf("Result: %d\n", result);
    return 0;
}

// Function definition
int add(int a, int b) {
    return a + b;
}



// --- pointers
/*Pointers are like arrows. 
They show where something is. 
If you know where a number is, you can use a pointer to find it easily.*/
int main() {
    int num = 10;
    int *ptr = &num;
    
    printf("Value: %d\n", *ptr);
    printf("Address: %p\n", ptr);
    
    return 0;
}



// --- structures
/*Think of a structure like a box with sections. 
Each section holds different things. 
You can make a "Student" box with a name section and an age section, 
and fill them with information.*/
#include <string.h>

struct Student {
    char name[50];
    int age;
};



int main() {
    struct Student s1;
    strcpy(s1.name, "Alice");
    s1.age = 20;
    
    printf("Name: %s\nAge: %d\n", s1.name, s1.age);
    
    return 0;
}



// --- file handling
/*You can talk to files on the computer, like reading a book. 
You can write things in files, or read things from files. 
It's like writing notes or reading stories.*/
int main() {
    FILE *file = fopen("data.txt", "w");
    fprintf(file, "Hello, File!");
    fclose(file);
    
    return 0;
}

