package com.example.a10_25_calculator2;

import java.util.Locale;

public class Calculator {
    private static final int MAX_INPUT_LENGTH = 15;
    private String currentInput = "0";
    private double storedValue = 0;
    private String pendingOperator = null;
    private boolean startNewNumber = true;
    private boolean hasError = false;

    public void onDigit(String digit) {
        if (hasError) resetAll();

        if (startNewNumber) {
            currentInput = digit.equals("0") ? "0" : digit;
            startNewNumber = false;
        } else {
            if (currentInput.equals("0")) {
                if (!digit.equals("0")) currentInput = digit;
            } else if (currentInput.equals("-0")) {
                if (!digit.equals("0")) currentInput = "-" + digit;
            } else if (currentInput.length() < MAX_INPUT_LENGTH) {
                currentInput += digit;
            }
        }
        refreshDisplay();
    }

    public void onComma() {
        if (hasError) resetAll();

        if (startNewNumber) {
            currentInput = "0.";
            startNewNumber = false;
        } else if (!currentInput.contains(".")) {
            currentInput += ".";
        }
        refreshDisplay();
    }

    public void onOperator(String operator) {
        if (hasError) return;

        // Если уже есть операция и введено второе число — считаем промежуточный результат
        if (pendingOperator != null && !startNewNumber) {
            if (!computePending()) return;   // деление на 0 -> показана ошибка
        } else {
            storedValue = parse(currentInput);
        }

        pendingOperator = operator;
        startNewNumber = true;
        refreshDisplay();
    }

    public void onEquals() {
        if (hasError || pendingOperator == null) return;

        double second = startNewNumber ? storedValue : parse(currentInput);
        Double result = calculate(storedValue, second, pendingOperator);
        if (result == null) {
            showError();
            return;
        }

        storedValue = result;
        currentInput = format(result);
        pendingOperator = null;
        startNewNumber = true;
        refreshDisplay();
    }

    public void onPercent() {
        if (hasError) return;

        double value = parse(currentInput);
        if ("+".equals(pendingOperator) || "-".equals(pendingOperator)) {
            value = storedValue * value / 100.0;
        } else {
            value = value / 100.0;
        }

        currentInput = format(value);
        startNewNumber = false;
        refreshDisplay();
    }

    public void onSign() {
        if (hasError) resetAll();
        if (currentInput.equals("0") || currentInput.equals("0.")) return;

        if (currentInput.startsWith("-")) {
            currentInput = currentInput.substring(1);
        } else {
            currentInput = "-" + currentInput;
        }
        refreshDisplay();
    }

    public void onClearChar() {
        if (hasError) {
            resetAll();
            return;
        }
        if (startNewNumber && currentInput.equals('0')) {
            currentInput = "0";
            return;
        }

        currentInput = currentInput.substring(0, currentInput.length() - 1);
        if (currentInput.isEmpty() || currentInput.equals("-")) {
            currentInput = "0";
            startNewNumber = true;
        }
        refreshDisplay();
    }

    public void resetAll() {
        currentInput = "0";
        storedValue = 0;
        pendingOperator = null;
        startNewNumber = true;
        hasError = false;
        refreshDisplay();
    }

    //  Вычисления

    /** Выполняет промежуточное вычисление storedValue (op) currentInput. */
    public boolean computePending() {
        double second = parse(currentInput);
        Double result = calculate(storedValue, second, pendingOperator);
        if (result == null) {
            showError();
            return false;
        }
        storedValue = result;
        currentInput = format(result);
        return true;
    }

    /** @return результат или null при делении на ноль */
    public Double calculate(double a, double b, String op) {
        if (op == null) return b;
        switch (op) {
            case "+": return a + b;
            case "-": return a - b;
            case "x": return a * b;
            case "/":
                if (b == 0) return null;
                return a / b;
            default:  return b;
        }
    }

    //  Вспомогательные

    public double parse(String s) {
        try {
            return Double.parseDouble(s);
        } catch (NumberFormatException e) {
            return 0;
        }
    }

    public String format(double value) {
        if (Double.isNaN(value) || Double.isInfinite(value)) return "0";

        if (Math.abs(value) >= 1e15) {
            return String.format(Locale.US, "%.6E", value);
        }

        String s = String.format(Locale.US, "%.10f", value);
        if (s.contains(".")) {
            s = s.replaceAll("0+$", "");
            if (s.endsWith(".")) s = s.substring(0, s.length() - 1);
        }
        if (s.equals("-0") || s.isEmpty()) s = "0";
        return s;
    }

    public String refreshDisplay() {
        return currentInput.replace('.', ',');
    }

    public void showError() {
        hasError = true;
        startNewNumber = true;
        pendingOperator = null;
        storedValue = 0;
        currentInput = "0";
    }
}
