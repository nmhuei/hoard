package I0;

import K.J;
import android.text.Editable;
import android.text.TextWatcher;
import android.widget.EditText;
import com.google.android.material.textfield.TextInputLayout;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class D implements TextWatcher {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f287a;
    public final /* synthetic */ EditText b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ TextInputLayout f288c;

    public D(TextInputLayout textInputLayout, EditText editText) {
        this.f288c = textInputLayout;
        this.b = editText;
        this.f287a = editText.getLineCount();
    }

    @Override // android.text.TextWatcher
    public final void afterTextChanged(Editable editable) {
        TextInputLayout textInputLayout = this.f288c;
        textInputLayout.u(!textInputLayout.A0, false);
        if (textInputLayout.f1909k) {
            textInputLayout.n(editable);
        }
        if (textInputLayout.f1925s) {
            textInputLayout.v(editable);
        }
        EditText editText = this.b;
        int lineCount = editText.getLineCount();
        int i2 = this.f287a;
        if (lineCount != i2) {
            if (lineCount < i2) {
                WeakHashMap weakHashMap = J.f401a;
                int minimumHeight = editText.getMinimumHeight();
                int i3 = textInputLayout.f1928t0;
                if (minimumHeight != i3) {
                    editText.setMinimumHeight(i3);
                }
            }
            this.f287a = lineCount;
        }
    }

    @Override // android.text.TextWatcher
    public final void beforeTextChanged(CharSequence charSequence, int i2, int i3, int i4) {
    }

    @Override // android.text.TextWatcher
    public final void onTextChanged(CharSequence charSequence, int i2, int i3, int i4) {
    }
}
