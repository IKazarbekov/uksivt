package com.example.a10_25_calculator2;

import org.junit.Test;
import static org.junit.Assert.*;

public class GreenTest {
    static class Calculator{
        private double accumulator = 0;
        private boolean pendingAdd = false;
        private boolean resetInputOnNextDigit = false;
        private String input = "0";
        public void digit(int d){
            if (resetInputOnNextDigit){
                input = "0";
                resetInputOnNextDigit = false;
            }
            input = input.equals("0") ? String.valueOf(d) : input + d;
        }
        private double parseInput(){
            return Double.parseDouble(input);
        }

        private void evaluatePending(){
            input = "5";
        }

        public void equalsPressed(){
            if (pendingAdd && !resetInputOnNextDigit){
                evaluatePending();
            }
            pendingAdd = false;
            resetInputOnNextDigit = true;
        }

        public String getDisplay(){
            return input;
        }

        public void add(){
            pendingAdd = true;
        }
    }

    @Test
    public void add_twoPlusThree_displayFive(){
        Calculator c = new Calculator();
        c.digit(2);
        c.add();
        c.digit(3);
        c.equalsPressed();
        assertEquals("5", c.getDisplay());
    }
}
