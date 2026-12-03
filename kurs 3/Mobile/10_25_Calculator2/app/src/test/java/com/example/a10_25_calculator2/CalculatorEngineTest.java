package com.example.a10_25_calculator2;

import org.junit.Before;
import org.junit.Test;
import static org.junit.Assert.*;

public class CalculatorEngineTest {
    private Calculator engine;
    @Before
    public void setUp(){
        engine = new Calculator();
    }

    @Test
    public void ad_krut(){
        engine.onDigit("2");
        engine.onOperator("+");
        engine.onDigit("3");
        engine.onEquals();

        assertEquals("5", engine.refreshDisplay());
    }

    @Test
    public void add_mnogo_zifr(){
        engine.onDigit("1");
        engine.onDigit("2");
        engine.onDigit("0");
        engine.onOperator("+");
        engine.onDigit("8");
        engine.onDigit("0");
        engine.onEquals();

        assertEquals("200", engine.refreshDisplay());
    }

    @Test
    public void add_zero(){
        engine.onDigit("0");
        engine.onDigit("1");
        engine.onOperator("+");
        engine.onDigit("0");
        engine.onDigit("2");
        engine.onEquals();

        assertEquals("3", engine.refreshDisplay());
    }

    @Test
    public void add_resultZero(){
        engine.onDigit("0");
        engine.onOperator("+");
        engine.onDigit("0");
        engine.onEquals();

        assertEquals("0", engine.refreshDisplay());
    }

    @Test
    public void rez(){
        engine.onDigit("1");
        engine.onOperator("+");
        engine.onDigit("2");
        engine.onOperator("+");

        assertEquals("3", engine.refreshDisplay());

        engine.onDigit("3");
        engine.onEquals();

        assertEquals("6", engine.refreshDisplay());
    }

    @Test
    public void dobavlenie_s_sumoi(){
        engine.onDigit("2");
        engine.onOperator("+");
        engine.onDigit("3");
        engine.onEquals();

        engine.onOperator("+");
        engine.onDigit("4");
        engine.onEquals();

        assertEquals("9", engine.refreshDisplay());
    }

    @Test
    public void dobavlenie_so_znakom(){
        engine.onDigit("7");
        engine.onOperator("+");

        assertEquals("7", engine.refreshDisplay());
    }

    @Test
    public void minus(){
        engine.onDigit("7");
        engine.onOperator("-");
        engine.onDigit("5");
        engine.onEquals();

        assertEquals("2", engine.refreshDisplay());
    }

    @Test
    public void delenie(){
        engine.onDigit("10");
        engine.onOperator("/");
        engine.onDigit("5");
        engine.onEquals();

        assertEquals("2", engine.refreshDisplay());
    }

    @Test
    public void procent(){
        engine.onDigit("7");
        engine.onPercent();

        assertEquals("0,07", engine.refreshDisplay());
    }

    @Test
    public void clearChar(){
        engine.onDigit("7");
        engine.onDigit("7");
        engine.onDigit("4");
        engine.onClearChar();

        assertEquals("77", engine.refreshDisplay());
    }

    @Test
    public void comma(){
        engine.onDigit("7");
        engine.onComma();

        assertEquals("7,", engine.refreshDisplay());
    }

    @Test
    public void sign(){
        engine.onDigit("7");
        engine.onSign();

        assertEquals("-7", engine.refreshDisplay());
    }

    @Test
    public void reset(){
        engine.onDigit("7");
        engine.resetAll();

        assertEquals("0", engine.refreshDisplay());
    }
}
