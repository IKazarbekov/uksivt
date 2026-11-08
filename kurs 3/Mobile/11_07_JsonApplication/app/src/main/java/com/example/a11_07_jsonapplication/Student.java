package com.example.a11_07_jsonapplication;

import androidx.annotation.NonNull;

public class Student {
    public String name;
    public int age;
    public int cours;
    public String group;
    public Student(String name, int age, int cours, String group){
        this.name = name;
        this.age = age;
        this.cours = cours;
        this.group = group;
    }

    @NonNull
    @Override
    public String toString() {
        return name + ", " + age + " лет, учится в группе "
                + group + " на " + cours + "курсе.";
    }
}
