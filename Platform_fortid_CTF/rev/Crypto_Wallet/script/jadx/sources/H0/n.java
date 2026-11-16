package H0;

import android.content.Context;
import android.graphics.Typeface;
import android.os.Handler;
import android.os.Looper;
import android.os.Message;
import android.util.Log;
import android.util.SparseArray;
import android.view.ActionMode;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.view.ViewGroup;
import androidx.emoji2.text.r;
import androidx.emoji2.text.u;
import androidx.fragment.app.AbstractComponentCallbacksC0075q;
import androidx.fragment.app.C0064f;
import androidx.fragment.app.I;
import androidx.fragment.app.L;
import androidx.fragment.app.Q;
import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import p011i.B;
import p011i.t;

/* JADX INFO: loaded from: classes.dex */
public final class n implements G.c {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static n f259e;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public Object f260a;
    public Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Object f261c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Object f262d;

    public n(int i2) {
        switch (i2) {
            case 3:
                this.f260a = new ArrayList();
                this.b = new HashMap();
                this.f261c = new HashMap();
                break;
            case 4:
                this.f260a = new p023o.f(0);
                this.b = new SparseArray();
                this.f261c = new p023o.h();
                this.f262d = new p023o.f(0);
                break;
            case 5:
            case 6:
            default:
                this.f260a = new Object();
                this.b = new Handler(Looper.getMainLooper(), new l(this));
                break;
            case 7:
                this.f260a = new J.b(10);
                this.b = new p023o.j(0);
                this.f261c = new ArrayList();
                this.f262d = new HashSet();
                break;
        }
    }

    public static n j() {
        if (f259e == null) {
            f259e = new n(0);
        }
        return f259e;
    }

    public void a(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (((ArrayList) this.f260a).contains(abstractComponentCallbacksC0075q)) {
            throw new IllegalStateException("Fragment already added: " + abstractComponentCallbacksC0075q);
        }
        synchronized (((ArrayList) this.f260a)) {
            ((ArrayList) this.f260a).add(abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1410k = true;
    }

    public boolean b(m mVar, int i2) {
        g gVar = (g) mVar.f257a.get();
        if (gVar == null) {
            return false;
        }
        ((Handler) this.b).removeCallbacksAndMessages(mVar);
        Handler handler = j.f235w;
        handler.sendMessage(handler.obtainMessage(1, i2, 0, gVar.f222a));
        return true;
    }

    public void c(Object obj, ArrayList arrayList, HashSet hashSet) {
        if (arrayList.contains(obj)) {
            return;
        }
        if (hashSet.contains(obj)) {
            throw new RuntimeException("This graph contains cyclic dependencies");
        }
        hashSet.add(obj);
        ArrayList arrayList2 = (ArrayList) ((p023o.j) this.b).get(obj);
        if (arrayList2 != null) {
            int size = arrayList2.size();
            for (int i2 = 0; i2 < size; i2++) {
                c(arrayList2.get(i2), arrayList, hashSet);
            }
        }
        hashSet.remove(obj);
        arrayList.add(obj);
    }

    public AbstractComponentCallbacksC0075q d(String str) {
        L l2 = (L) ((HashMap) this.b).get(str);
        if (l2 != null) {
            return l2.f1296c;
        }
        return null;
    }

    public AbstractComponentCallbacksC0075q e(String str) {
        for (L l2 : ((HashMap) this.b).values()) {
            if (l2 != null) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qE = l2.f1296c;
                if (!str.equals(abstractComponentCallbacksC0075qE.f1406e)) {
                    abstractComponentCallbacksC0075qE = abstractComponentCallbacksC0075qE.f1419t.f1250c.e(str);
                }
                if (abstractComponentCallbacksC0075qE != null) {
                    return abstractComponentCallbacksC0075qE;
                }
            }
        }
        return null;
    }

    public p009h.e f(p009h.a aVar) {
        ArrayList arrayList = (ArrayList) this.f261c;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            p009h.e eVar = (p009h.e) arrayList.get(i2);
            if (eVar != null && eVar.b == aVar) {
                return eVar;
            }
        }
        p009h.e eVar2 = new p009h.e((Context) this.b, aVar);
        arrayList.add(eVar2);
        return eVar2;
    }

    public ArrayList g() {
        ArrayList arrayList = new ArrayList();
        for (L l2 : ((HashMap) this.b).values()) {
            if (l2 != null) {
                arrayList.add(l2);
            }
        }
        return arrayList;
    }

    public ArrayList h() {
        ArrayList arrayList = new ArrayList();
        for (L l2 : ((HashMap) this.b).values()) {
            if (l2 != null) {
                arrayList.add(l2.f1296c);
            } else {
                arrayList.add(null);
            }
        }
        return arrayList;
    }

    public List i() {
        ArrayList arrayList;
        if (((ArrayList) this.f260a).isEmpty()) {
            return Collections.emptyList();
        }
        synchronized (((ArrayList) this.f260a)) {
            arrayList = new ArrayList((ArrayList) this.f260a);
        }
        return arrayList;
    }

    public boolean k(g gVar) {
        m mVar = (m) this.f261c;
        return (mVar == null || gVar == null || mVar.f257a.get() != gVar) ? false : true;
    }

    public void l(L l2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
        String str = abstractComponentCallbacksC0075q.f1406e;
        HashMap map = (HashMap) this.b;
        if (map.get(str) != null) {
            return;
        }
        map.put(abstractComponentCallbacksC0075q.f1406e, l2);
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Added fragment to active set " + abstractComponentCallbacksC0075q);
        }
    }

    public void m(L l2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
        if (abstractComponentCallbacksC0075q.f1386A) {
            ((I) this.f262d).d(abstractComponentCallbacksC0075q);
        }
        if (((L) ((HashMap) this.b).put(abstractComponentCallbacksC0075q.f1406e, null)) != null && Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Removed fragment from active set " + abstractComponentCallbacksC0075q);
        }
    }

    public boolean n(p009h.a aVar, MenuItem menuItem) {
        return ((ActionMode.Callback) this.f260a).onActionItemClicked(f(aVar), new t((Context) this.b, (E.a) menuItem));
    }

    public boolean o(p009h.a aVar, p011i.m mVar) {
        p009h.e eVarF = f(aVar);
        p023o.j jVar = (p023o.j) this.f262d;
        Menu b = (Menu) jVar.get(mVar);
        if (b == null) {
            b = new B((Context) this.b, mVar);
            jVar.put(mVar, b);
        }
        return ((ActionMode.Callback) this.f260a).onCreateActionMode(eVarF, b);
    }

    public void p(g gVar) {
        synchronized (this.f260a) {
            try {
                if (k(gVar)) {
                    m mVar = (m) this.f261c;
                    if (!mVar.f258c) {
                        mVar.f258c = true;
                        ((Handler) this.b).removeCallbacksAndMessages(mVar);
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    @Override // G.c
    public void q() {
        View view = (View) this.f260a;
        view.clearAnimation();
        ((ViewGroup) this.b).endViewTransition(view);
        ((C0064f) this.f261c).d();
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Animation from operation " + ((Q) this.f262d) + " has been cancelled.");
        }
    }

    public void r(g gVar) {
        synchronized (this.f260a) {
            try {
                if (k(gVar)) {
                    m mVar = (m) this.f261c;
                    if (mVar.f258c) {
                        mVar.f258c = false;
                        s(mVar);
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public void s(m mVar) {
        int i2 = mVar.b;
        if (i2 == -2) {
            return;
        }
        if (i2 <= 0) {
            i2 = i2 == -1 ? 1500 : 2750;
        }
        Handler handler = (Handler) this.b;
        handler.removeCallbacksAndMessages(mVar);
        handler.sendMessageDelayed(Message.obtain(handler, 0, mVar), i2);
    }

    public void t() {
        m mVar = (m) this.f262d;
        if (mVar != null) {
            this.f261c = mVar;
            this.f262d = null;
            g gVar = (g) mVar.f257a.get();
            if (gVar == null) {
                this.f261c = null;
            } else {
                Handler handler = j.f235w;
                handler.sendMessage(handler.obtainMessage(0, gVar.f222a));
            }
        }
    }

    public n(Typeface typeface, Q.b bVar) {
        int i2;
        int i3;
        this.f262d = typeface;
        this.f260a = bVar;
        this.f261c = new r(1024);
        int iA = bVar.a(6);
        if (iA != 0) {
            int i4 = iA + bVar.f477a;
            i2 = ((ByteBuffer) bVar.f479d).getInt(((ByteBuffer) bVar.f479d).getInt(i4) + i4);
        } else {
            i2 = 0;
        }
        this.b = new char[i2 * 2];
        int iA2 = bVar.a(6);
        if (iA2 != 0) {
            int i5 = iA2 + bVar.f477a;
            i3 = ((ByteBuffer) bVar.f479d).getInt(((ByteBuffer) bVar.f479d).getInt(i5) + i5);
        } else {
            i3 = 0;
        }
        for (int i6 = 0; i6 < i3; i6++) {
            u uVar = new u(this, i6);
            Q.a aVarC = uVar.c();
            int iA3 = aVarC.a(4);
            Character.toChars(iA3 != 0 ? ((ByteBuffer) aVarC.f479d).getInt(iA3 + aVarC.f477a) : 0, (char[]) this.b, i6 * 2);
            A.a.i(uVar.b() > 0, "invalid metadata codepoint length");
            ((r) this.f261c).a(uVar, 0, uVar.b() - 1);
        }
    }
}
