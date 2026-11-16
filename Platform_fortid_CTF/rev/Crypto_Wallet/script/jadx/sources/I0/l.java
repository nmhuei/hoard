package I0;

import K.InterfaceC0023o;
import K.f0;
import K.h0;
import android.view.View;
import com.fortid.cryptowallet.MainActivity;
import com.google.android.material.textfield.TextInputEditText;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class l implements InterfaceC0023o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ Object f312a;

    public /* synthetic */ l(Object obj) {
        this.f312a = obj;
    }

    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        Object next;
        int i2 = MainActivity.f1624C;
        T0.c.e(view, "view");
        f0 f0Var = h0Var.f456a;
        int i3 = f0Var.f(8).f47d;
        MainActivity mainActivity = (MainActivity) this.f312a;
        mainActivity.f1626B = i3;
        view.setPadding(view.getPaddingLeft(), view.getPaddingTop(), view.getPaddingRight(), mainActivity.t(24) + mainActivity.f1625A + Math.max(mainActivity.f1626B, f0Var.f(7).f47d));
        Iterator it = mainActivity.f1628y.iterator();
        do {
            if (!it.hasNext()) {
                next = null;
                break;
            }
            next = it.next();
        } while (!((TextInputEditText) next).hasFocus());
        TextInputEditText textInputEditText = (TextInputEditText) next;
        if (textInputEditText != null) {
            mainActivity.x(textInputEditText);
        }
        return h0Var;
    }
}
