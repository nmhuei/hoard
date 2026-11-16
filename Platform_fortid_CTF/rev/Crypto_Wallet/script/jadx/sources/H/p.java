package H;

import K.P;
import K.V;
import android.animation.ValueAnimator;
import android.os.Handler;
import android.view.View;
import androidx.fragment.app.C0067i;
import androidx.fragment.app.Q;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class p implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f213a = 0;
    public Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Object f214c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Object f215d;

    public /* synthetic */ p() {
    }

    @Override // java.lang.Runnable
    public final void run() {
        Object objCall;
        switch (this.f213a) {
            case 0:
                try {
                    objCall = ((g) this.b).call();
                } catch (Exception unused) {
                    objCall = null;
                }
                ((Handler) this.f215d).post(new a((h) this.f214c, 1, objCall));
                break;
            case 1:
                P.h((View) this.b, (B.i) this.f214c);
                ((ValueAnimator) this.f215d).start();
                break;
            default:
                ArrayList arrayList = (ArrayList) this.b;
                Q q2 = (Q) this.f214c;
                if (arrayList.contains(q2)) {
                    arrayList.remove(q2);
                    ((C0067i) this.f215d).getClass();
                    X.d.a(q2.f1312c.f1390E, q2.f1311a);
                }
                break;
        }
    }

    public p(C0067i c0067i, ArrayList arrayList, Q q2) {
        this.f215d = c0067i;
        this.b = arrayList;
        this.f214c = q2;
    }

    public p(View view, V v2, B.i iVar, ValueAnimator valueAnimator) {
        this.b = view;
        this.f214c = iVar;
        this.f215d = valueAnimator;
    }
}
