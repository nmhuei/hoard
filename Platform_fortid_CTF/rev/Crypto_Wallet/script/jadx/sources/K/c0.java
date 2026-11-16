package K;

import android.view.DisplayCutout;
import android.view.WindowInsets;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public class c0 extends b0 {
    public c0(h0 h0Var, WindowInsets windowInsets) {
        super(h0Var, windowInsets);
    }

    @Override // K.f0
    public h0 a() {
        return h0.g(null, this.f434c.consumeDisplayCutout());
    }

    @Override // K.f0
    public C0016h e() {
        DisplayCutout displayCutout = this.f434c.getDisplayCutout();
        if (displayCutout == null) {
            return null;
        }
        return new C0016h(displayCutout);
    }

    @Override // K.a0, K.f0
    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof c0)) {
            return false;
        }
        c0 c0Var = (c0) obj;
        return Objects.equals(this.f434c, c0Var.f434c) && Objects.equals(this.g, c0Var.g);
    }

    @Override // K.f0
    public int hashCode() {
        return this.f434c.hashCode();
    }
}
