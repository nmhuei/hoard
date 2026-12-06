package androidx.fragment.app;

import android.util.Log;
import java.util.HashMap;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class I extends androidx.lifecycle.J {
    public final boolean f;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final HashMap f1279c = new HashMap();

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final HashMap f1280d = new HashMap();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final HashMap f1281e = new HashMap();
    public boolean g = false;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f1282h = false;

    public I(boolean z2) {
        this.f = z2;
    }

    @Override // androidx.lifecycle.J
    public final void a() {
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "onCleared called for " + this);
        }
        this.g = true;
    }

    public final void b(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "Clearing non-config state for " + abstractComponentCallbacksC0075q);
        }
        c(abstractComponentCallbacksC0075q.f1406e);
    }

    public final void c(String str) {
        HashMap map = this.f1280d;
        I i2 = (I) map.get(str);
        if (i2 != null) {
            i2.a();
            map.remove(str);
        }
        HashMap map2 = this.f1281e;
        androidx.lifecycle.L l2 = (androidx.lifecycle.L) map2.get(str);
        if (l2 != null) {
            l2.a();
            map2.remove(str);
        }
    }

    public final void d(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        if (this.f1282h) {
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "Ignoring removeRetainedFragment as the state is already saved");
            }
        } else {
            if (this.f1279c.remove(abstractComponentCallbacksC0075q.f1406e) == null || !Log.isLoggable("FragmentManager", 2)) {
                return;
            }
            Log.v("FragmentManager", "Updating retained Fragments: Removed " + abstractComponentCallbacksC0075q);
        }
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || I.class != obj.getClass()) {
            return false;
        }
        I i2 = (I) obj;
        return this.f1279c.equals(i2.f1279c) && this.f1280d.equals(i2.f1280d) && this.f1281e.equals(i2.f1281e);
    }

    public final int hashCode() {
        return this.f1281e.hashCode() + ((this.f1280d.hashCode() + (this.f1279c.hashCode() * 31)) * 31);
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder("FragmentManagerViewModel{");
        sb.append(Integer.toHexString(System.identityHashCode(this)));
        sb.append("} Fragments (");
        Iterator it = this.f1279c.values().iterator();
        while (it.hasNext()) {
            sb.append(it.next());
            if (it.hasNext()) {
                sb.append(", ");
            }
        }
        sb.append(") Child Non Config (");
        Iterator it2 = this.f1280d.keySet().iterator();
        while (it2.hasNext()) {
            sb.append((String) it2.next());
            if (it2.hasNext()) {
                sb.append(", ");
            }
        }
        sb.append(") ViewModelStores (");
        Iterator it3 = this.f1281e.keySet().iterator();
        while (it3.hasNext()) {
            sb.append((String) it3.next());
            if (it3.hasNext()) {
                sb.append(", ");
            }
        }
        sb.append(')');
        return sb.toString();
    }
}
