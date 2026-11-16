package p005d0;

import X.d;
import android.view.View;
import java.util.ArrayList;
import java.util.HashMap;

/* JADX INFO: loaded from: classes.dex */
public final class u {
    public final View b;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final HashMap f2071a = new HashMap();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ArrayList f2072c = new ArrayList();

    public u(View view) {
        this.b = view;
    }

    public final boolean equals(Object obj) {
        if (!(obj instanceof u)) {
            return false;
        }
        u uVar = (u) obj;
        return this.b == uVar.b && this.f2071a.equals(uVar.f2071a);
    }

    public final int hashCode() {
        return this.f2071a.hashCode() + (this.b.hashCode() * 31);
    }

    public final String toString() {
        String strE = d.e(("TransitionValues@" + Integer.toHexString(hashCode()) + ":\n") + "    view = " + this.b + "\n", "    values:");
        HashMap map = this.f2071a;
        for (String str : map.keySet()) {
            strE = strE + "    " + str + ": " + map.get(str) + "\n";
        }
        return strE;
    }
}
