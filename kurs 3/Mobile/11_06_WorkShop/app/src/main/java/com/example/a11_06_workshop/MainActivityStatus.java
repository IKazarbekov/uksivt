package com.example.a11_06_workshop;

import android.content.Intent;
import android.os.Bundle;
import android.os.CountDownTimer;
import android.widget.ProgressBar;
import android.widget.TextView;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

import java.util.Random;

public class MainActivityStatus extends AppCompatActivity {

    CountDownTimer timer;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        setContentView(R.layout.activity_main_status);
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main), (v, insets) -> {
            Insets systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars());
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom);
            return insets;
        });

        var intent = new Intent(this, MainActivityEnd.class);
        intent.putExtras(getIntent());
        ProgressBar progressBar = findViewById(R.id.progressBarStatus);
        TextView tvSpeed = findViewById(R.id.tvSpeed);
        Random rnd = new Random();

        timer = new CountDownTimer(100000, 1000) {
            @Override
            public void onFinish() {
                startActivity(intent);
            }

            @Override
            public void onTick(long millisUntilFinished) {
                int addition = rnd.nextInt(40);
                progressBar.setProgress(progressBar.getProgress() + addition);
                tvSpeed.setText(addition + "Mb/s");
                if (progressBar.getProgress() >= 100){
                    cancel();
                    onFinish();
                }
            }
        }.start();
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        timer.cancel();
    }
}