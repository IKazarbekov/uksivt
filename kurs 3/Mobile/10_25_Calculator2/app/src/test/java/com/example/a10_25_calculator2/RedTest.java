package com.example.a10_25_calculator2;

public class RedTest {
    static class Calculator{
        private String input = "0";
        private boolean resetInputOnNextDigit = false;
        public void digit(int d){
            if (resetInputOnNextDigit){
                input = "0";
                resetInputOnNextDigit = false;
            }
            input = input.equals("0") ? String.valueOf(d) : input + d;
        }
        public void equalsPressed(){}
        public String getDisplay(){
            return input;
        }
    }
}
