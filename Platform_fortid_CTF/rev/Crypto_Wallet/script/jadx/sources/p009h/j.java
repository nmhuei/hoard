package p009h;

import A.a;
import K.K;
import android.view.View;
import android.view.animation.BaseInterpolator;
import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class j {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public BaseInterpolator f2425c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public a f2426d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f2427e;
    public long b = -1;
    public final i f = new i(this);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ArrayList f2424a = new ArrayList();

    public final void a() {
        if (this.f2427e) {
            Iterator it = this.f2424a.iterator();
            while (it.hasNext()) {
                ((K) it.next()).b();
            }
            this.f2427e = false;
        }
    }

    public final void b() {
        View view;
        if (this.f2427e) {
            return;
        }
        for (K k2 : this.f2424a) {
            long j2 = this.b;
            if (j2 >= 0) {
                k2.c(j2);
            }
            BaseInterpolator baseInterpolator = this.f2425c;
            if (baseInterpolator != null && (view = (View) k2.f405a.get()) != null) {
                view.animate().setInterpolator(baseInterpolator);
            }
            if (this.f2426d != null) {
                k2.d(this.f);
            }
            View view2 = (View) k2.f405a.get();
            if (view2 != null) {
                view2.animate().start();
            }
        }
        this.f2427e = true;
    }
}
