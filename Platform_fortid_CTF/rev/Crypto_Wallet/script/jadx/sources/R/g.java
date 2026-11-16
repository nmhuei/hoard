package R;

import android.text.InputFilter;
import android.widget.TextView;

/* JADX INFO: loaded from: classes.dex */
public final class g extends P.e {
    public final f g;

    public g(TextView textView) {
        this.g = new f(textView);
    }

    @Override // P.e
    public final void S(boolean z2) {
        if (androidx.emoji2.text.i.f1198k != null) {
            this.g.S(z2);
        }
    }

    @Override // P.e
    public final void T(boolean z2) {
        boolean z3 = androidx.emoji2.text.i.f1198k != null;
        f fVar = this.g;
        if (z3) {
            fVar.T(z2);
        } else {
            fVar.f589i = z2;
        }
    }

    @Override // P.e
    public final InputFilter[] u(InputFilter[] inputFilterArr) {
        return !(androidx.emoji2.text.i.f1198k != null) ? inputFilterArr : this.g.u(inputFilterArr);
    }
}
