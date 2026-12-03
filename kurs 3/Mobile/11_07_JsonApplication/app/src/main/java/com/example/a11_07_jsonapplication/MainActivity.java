package com.example.a11_07_jsonapplication;

import android.os.Bundle;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

import android.widget.ArrayAdapter;

import android.widget.Button;
import android.widget.ListView;
import android.widget.EditText;
import android.widget.Toast;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.reflect.TypeToken;

import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;

import java.lang.reflect.Type;
import java.util.ArrayList;
import java.util.List;

public class MainActivity extends AppCompatActivity {

    private static final String FILE_NAME = "students.json";

    private final Gson gson = new GsonBuilder().setPrettyPrinting().create();

    private List<Student> students;

    private ArrayAdapter<Student> adapter;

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
        EditText etAge = findViewById(R.id.etAge);
        EditText etCours = findViewById(R.id.etKurs);
        EditText etGroup = findViewById(R.id.etGroup);
        ListView listView = findViewById(R.id.listView);
        Button btnAdd = findViewById(R.id.btnAdd);

        students = loadStudents();

        adapter = new ArrayAdapter<>(this,
                android.R.layout.simple_list_item_1);

        listView.setAdapter(adapter);

        btnAdd.setOnClickListener(v -> {
            String name = etName.getText().toString().trim();
            String age = etName.getText().toString().trim();
            String cours = etName.getText().toString().trim();
            String group = etName.getText().toString().trim();

            if (name.isEmpty() || age.isEmpty() || cours.isEmpty() || group.isEmpty()){
                Toast.makeText(this, "Заполните все поля", Toast.LENGTH_SHORT);
                return;
            }
        });

    }


}