package K;

import android.os.Build;
import android.view.View;
import android.view.WindowInsets;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class A implements View.OnApplyWindowInsetsListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public h0 f396a = null;
    public final /* synthetic */ View b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ InterfaceC0023o f397c;

    public A(View view, InterfaceC0023o interfaceC0023o) {
        this.b = view;
        this.f397c = interfaceC0023o;
    }

    @Override // android.view.View.OnApplyWindowInsetsListener
    public WindowInsets onApplyWindowInsets(View view, WindowInsets windowInsets) {
        h0 h0VarG = h0.g(view, windowInsets);
        int i2 = Build.VERSION.SDK_INT;
        InterfaceC0023o interfaceC0023o = this.f397c;
        if (i2 < 30) {
            B.a(windowInsets, this.b);
            if (h0VarG.equals(this.f396a)) {
                return interfaceC0023o.b(view, h0VarG).f();
            }
        }
        this.f396a = h0VarG;
        h0 h0VarB = interfaceC0023o.b(view, h0VarG);
        if (i2 >= 30) {
            return h0VarB.f();
        }
        WeakHashMap weakHashMap = J.f401a;
        AbstractC0033z.c(view);
        return h0VarB.f();
    }
}
