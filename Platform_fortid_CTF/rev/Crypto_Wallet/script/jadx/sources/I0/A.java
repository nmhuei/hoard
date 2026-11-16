package I0;

import android.text.method.PasswordTransformationMethod;
import android.view.View;
import android.widget.EditText;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class A extends t {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f279e;
    public EditText f;
    public final ViewOnClickListenerC0000a g;

    public A(s sVar, int i2) {
        super(sVar);
        this.f279e = R.drawable.design_password_eye;
        this.g = new ViewOnClickListenerC0000a(2, this);
        if (i2 != 0) {
            this.f279e = i2;
        }
    }

    @Override // I0.t
    public final void b() {
        q();
    }

    @Override // I0.t
    public final int c() {
        return R.string.password_toggle_content_description;
    }

    @Override // I0.t
    public final int d() {
        return this.f279e;
    }

    @Override // I0.t
    public final View.OnClickListener f() {
        return this.g;
    }

    @Override // I0.t
    public final boolean k() {
        return true;
    }

    @Override // I0.t
    public final boolean l() {
        EditText editText = this.f;
        return !(editText != null && (editText.getTransformationMethod() instanceof PasswordTransformationMethod));
    }

    @Override // I0.t
    public final void m(EditText editText) {
        this.f = editText;
        q();
    }

    @Override // I0.t
    public final void r() {
        EditText editText = this.f;
        if (editText != null) {
            if (editText.getInputType() == 16 || editText.getInputType() == 128 || editText.getInputType() == 144 || editText.getInputType() == 224) {
                this.f.setTransformationMethod(PasswordTransformationMethod.getInstance());
            }
        }
    }

    @Override // I0.t
    public final void s() {
        EditText editText = this.f;
        if (editText != null) {
            editText.setTransformationMethod(PasswordTransformationMethod.getInstance());
        }
    }
}
