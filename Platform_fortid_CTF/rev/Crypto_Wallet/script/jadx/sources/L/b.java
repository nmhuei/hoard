package L;

import K.J;
import android.view.accessibility.AccessibilityManager;
import android.widget.AutoCompleteTextView;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class b implements AccessibilityManager.TouchExplorationStateChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final I0.l f483a;

    public b(I0.l lVar) {
        this.f483a = lVar;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj instanceof b) {
            return this.f483a.equals(((b) obj).f483a);
        }
        return false;
    }

    public final int hashCode() {
        return this.f483a.hashCode();
    }

    @Override // android.view.accessibility.AccessibilityManager.TouchExplorationStateChangeListener
    public final void onTouchExplorationStateChanged(boolean z2) {
        I0.n nVar = (I0.n) this.f483a.f312a;
        AutoCompleteTextView autoCompleteTextView = nVar.f315h;
        if (autoCompleteTextView == null || A.a.V(autoCompleteTextView)) {
            return;
        }
        int i2 = z2 ? 2 : 1;
        WeakHashMap weakHashMap = J.f401a;
        nVar.f353d.setImportantForAccessibility(i2);
    }
}
