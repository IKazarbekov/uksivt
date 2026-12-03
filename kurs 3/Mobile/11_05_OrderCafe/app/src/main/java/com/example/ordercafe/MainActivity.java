package com.example.ordercafe;

import android.content.Intent;
import android.os.Bundle;
import android.widget.EditText;
import android.widget.RadioButton;
import android.widget.RadioGroup;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

public class MainActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        setContentView(R.layout.activity_main);
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main), (v, insets) -> {
            Insets systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars());
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom);
            return insets;
        });

        EditText etName = findViewById(R.id.etName);
        Spinner spinner = findViewById(R.id.spinnerCoffee);
        RadioGroup group = findViewById(R.id.rbg);

        findViewById(R.id.btnOrder).setOnClickListener(v -> {
            String name = etName.getText().toString().trim();
            if (name.isEmpty()){
                etName.setError(getString(R.string.order_ready));
                Toast.makeText(this, R.string.not_name, Toast.LENGTH_SHORT).show();
                return;
            }

            Toast.makeText(this, R.string.order_ready, Toast.LENGTH_LONG).show();
            Intent intent = new Intent(this, OrderStatusActivity.class);

            intent.putExtra("name", name);
            intent.putExtra("coffee",
                    spinner.getSelectedItem().toString());

            int checkedId = group.getCheckedRadioButtonId();
            if (checkedId != -1){
                RadioButton rb = findViewById(checkedId);
                if (rb != null)
                    intent.putExtra("addition", rb.getText().toString());
            }
            else{
                intent.putExtra("addition","Добавки нет");
            }

            startActivity(intent);
        });
    }
}