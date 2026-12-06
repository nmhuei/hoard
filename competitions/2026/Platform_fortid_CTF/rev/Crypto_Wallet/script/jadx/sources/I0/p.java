package I0;

import android.widget.EditText;
import com.google.android.material.textfield.TextInputLayout;

/* JADX INFO: loaded from: classes.dex */
public final class p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ s f327a;

    public p(s sVar) {
        this.f327a = sVar;
    }

    public final void a(TextInputLayout textInputLayout) {
        s sVar = this.f327a;
        if (sVar.f347s == textInputLayout.getEditText()) {
            return;
        }
        EditText editText = sVar.f347s;
        o oVar = sVar.f350v;
        if (editText != null) {
            editText.removeTextChangedListener(oVar);
            if (sVar.f347s.getOnFocusChangeListener() == sVar.b().e()) {
                sVar.f347s.setOnFocusChangeListener(null);
            }
        }
        EditText editText2 = textInputLayout.getEditText();
        sVar.f347s = editText2;
        if (editText2 != null) {
            editText2.addTextChangedListener(oVar);
        }
        sVar.b().m(sVar.f347s);
        sVar.j(sVar.b());
    }
}
