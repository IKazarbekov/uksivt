package com.example.ordercafe;

import android.os.Bundle;

import android.content.Intent;
import android.os.CountDownTimer;
import android.view.View;
import android.widget.ProgressBar;
import android.widget.TextView;
import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

import org.w3c.dom.Text;

public class OrderStatusActivity extends AppCompatActivity {

    private CountDownTimer timer;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        setContentView(R.layout.activity_order_status);


        ProgressBar progressBar = findViewById(R.id.progressBar);
        TextView tvStatus = findViewById(R.id.tvOrderStatus);

        Intent i = getIntent();
        tvStatus.setText("Заказ готовится для " + i.getStringExtra("name") + "c " + i.getStringExtra("coffee") + " и " + i.getStringExtra("addition"));

        timer = new CountDownTimer(10000, 100){
            @Override
            public void onTick(long msLeft) {
                progressBar.setProgress((int) ((10000 - msLeft) / 100));
            }

            @Override
            public void onFinish() {
                progressBar.setVisibility(View.GONE);
                tvStatus.setText(getString(R.string.sps));
            }
        }.start();
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        timer.cancel();
    }
}