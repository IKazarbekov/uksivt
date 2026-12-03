package com.example.a11_06_workshop;

import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.AdapterView;
import android.widget.EditText;
import android.widget.ImageView;
import android.widget.RadioButton;
import android.widget.RadioGroup;
import android.widget.SeekBar;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;
import android.widget.RadioButton;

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

        SeekBar sbCount = findViewById(R.id.sbCount);
        EditText etName = findViewById(R.id.etName);
        Spinner sGame = findViewById(R.id.spinnerGame);
        RadioGroup group = findViewById(R.id.rgMethod);
        ImageView ivGame = findViewById(R.id.ivGame);
        ImageView ivFon = findViewById(R.id.ivFon);
        TextView tvGraphics = findViewById(R.id.tvGraphics);

        sbCount.setOnSeekBarChangeListener(new SeekBar.OnSeekBarChangeListener() {
            @Override
            public void onProgressChanged(SeekBar seekBar, int progress, boolean fromUser) {
                ivFon.setAlpha(progress);
                tvGraphics.setText(getString(R.string.count_txt, progress));
            }

            @Override
            public void onStartTrackingTouch(SeekBar seekBar) {

            }

            @Override
            public void onStopTrackingTouch(SeekBar seekBar) {

            }
        });

        sGame.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
            @Override
            public void onItemSelected(AdapterView<?> parent, View view, int position, long id) {
                switch (position){
                    case 0:
                        ivGame.setImageResource(R.drawable.cod);
                        ivFon.setImageResource(R.drawable.cod);
                    break;
                    case 1:
                        ivFon.setImageResource(R.drawable.etqwfon);
                        ivGame.setImageResource(R.drawable.etqw);
                    break;
                    case 2:
                        ivFon.setImageResource(R.drawable.ultrafon);
                        ivGame.setImageResource(R.drawable.ultra);
                    break;
                }
            }



            @Override
            public void onNothingSelected(AdapterView<?> parent) {

            }
        });

        findViewById(R.id.buttonOrder).setOnClickListener(v -> {
            var name = etName.getText().toString().trim();
            if (name.isEmpty()){
                Toast.makeText(this, R.string.errorName, Toast.LENGTH_SHORT).show();
                return;
            }
            var count = sbCount.getProgress();
            var id = group.getCheckedRadioButtonId();
            if (id == -1){
                Toast.makeText(this, R.string.errorMethod, Toast.LENGTH_SHORT).show();
                return;
            }
            RadioButton rbMethod = findViewById(id);
            if (rbMethod == null){
                Toast.makeText(this, R.string.errorMethod, Toast.LENGTH_SHORT).show();
                return;
            }
            String method = rbMethod.getText().toString();
            String game = sGame.getSelectedItem().toString();

            var intent = new Intent(this, MainActivityStatus.class);
            intent.putExtra("name", name);
            intent.putExtra("count", count);
            intent.putExtra("method", method);
            intent.putExtra("game", game);
            intent.putExtra("game_index", sGame.getSelectedItemPosition());
            startActivity(intent);
        });

    }
}