package com.example.a11_06_workshop;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.TextView;

import androidx.activity.EdgeToEdge;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;

public class MainActivityEnd extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        setContentView(R.layout.activity_main_end);
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main), (v, insets) -> {
            Insets systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars());
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom);
            return insets;
        });

        TextView tvName = findViewById(R.id.tvName);
        TextView tvMethod = findViewById(R.id.tvMethod);
        TextView tvGame = findViewById(R.id.tvGame);
        ImageView iGame = findViewById(R.id.ivGame);
        TextView tvResult = findViewById(R.id.tvResult);
        Button bReturn = findViewById(R.id.bReturn);

        var intent = getIntent();
        var name = intent.getStringExtra("name");
        var method = intent.getStringExtra("method");
        var game = intent.getStringExtra("game");
        int game_index = intent.getIntExtra("game_index", 0);
        int count = intent.getIntExtra("count", 0);

        tvName.setText(getString(R.string.you_name, name));
        tvGame.setText(getString(R.string.order_name, game, count));
        tvMethod.setText(getString(R.string.method_name, method));
        tvResult.setText(getString(R.string.result));

        switch (game_index){
            case 0:
                iGame.setImageResource(R.drawable.cod);
                tvResult.setText(getString(R.string.result, 1000 * count));
                break;
            case 1:
                iGame.setImageResource(R.drawable.etqw);
                tvResult.setText(getString(R.string.result, 2000 * count));
                break;
            case 2:
                iGame.setImageResource(R.drawable.ultra);
                tvResult.setText(getString(R.string.result, 1500 * count));
            break;
        }

        bReturn.setOnClickListener(v -> {
            startActivity(new Intent(this, MainActivity.class));
        });
    }


}