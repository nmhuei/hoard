package p013j;

import android.content.Context;
import android.view.View;
import android.view.Window;
import p011i.C0107a;

/* JADX INFO: loaded from: classes.dex */
public final class c1 implements View.OnClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0107a f2702a;
    public final /* synthetic */ d1 b;

    public c1(d1 d1Var) {
        this.b = d1Var;
        Context context = d1Var.f2703a.getContext();
        CharSequence charSequence = d1Var.f2707h;
        C0107a c0107a = new C0107a();
        c0107a.f2459e = 4096;
        c0107a.g = 4096;
        c0107a.f2464l = null;
        c0107a.f2465m = null;
        c0107a.f2466n = false;
        c0107a.f2467o = false;
        c0107a.f2468p = 16;
        c0107a.f2461i = context;
        c0107a.f2456a = charSequence;
        this.f2702a = c0107a;
    }

    @Override // android.view.View.OnClickListener
    public final void onClick(View view) {
        d1 d1Var = this.b;
        Window.Callback callback = d1Var.f2710k;
        if (callback == null || !d1Var.f2711l) {
            return;
        }
        callback.onMenuItemSelected(0, this.f2702a);
    }
}
