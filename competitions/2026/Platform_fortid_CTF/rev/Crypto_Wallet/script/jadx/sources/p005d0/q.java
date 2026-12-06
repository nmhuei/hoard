package p005d0;

import android.widget.FrameLayout;
import com.fortid.cryptowallet.R;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import java.util.Iterator;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public abstract class q {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final C0090a f2067a;
    public static final ThreadLocal b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final ArrayList f2068c;

    static {
        C0090a c0090a = new C0090a();
        c0090a.f2015A = new ArrayList();
        c0090a.f2018D = false;
        c0090a.f2019E = 0;
        c0090a.f2016B = false;
        c0090a.I(new h(2));
        c0090a.I(new C0095f());
        c0090a.I(new h(1));
        f2067a = c0090a;
        b = new ThreadLocal();
        f2068c = new ArrayList();
    }

    public static void a(FrameLayout frameLayout, m mVar) {
        ArrayList arrayList = f2068c;
        if (arrayList.contains(frameLayout) || !frameLayout.isLaidOut()) {
            return;
        }
        arrayList.add(frameLayout);
        if (mVar == null) {
            mVar = f2067a;
        }
        m mVarClone = mVar.clone();
        ArrayList arrayList2 = (ArrayList) b().get(frameLayout);
        if (arrayList2 != null && arrayList2.size() > 0) {
            Iterator it = arrayList2.iterator();
            while (it.hasNext()) {
                ((m) it.next()).w(frameLayout);
            }
        }
        mVarClone.h(frameLayout, true);
        if (frameLayout.getTag(R.id.transition_current_scene) != null) {
            throw new ClassCastException();
        }
        frameLayout.setTag(R.id.transition_current_scene, null);
        p pVar = new p();
        pVar.f2066a = mVarClone;
        pVar.b = frameLayout;
        frameLayout.addOnAttachStateChangeListener(pVar);
        frameLayout.getViewTreeObserver().addOnPreDrawListener(pVar);
    }

    public static f b() {
        f fVar;
        ThreadLocal threadLocal = b;
        WeakReference weakReference = (WeakReference) threadLocal.get();
        if (weakReference != null && (fVar = (f) weakReference.get()) != null) {
            return fVar;
        }
        f fVar2 = new f(0);
        threadLocal.set(new WeakReference(fVar2));
        return fVar2;
    }
}
