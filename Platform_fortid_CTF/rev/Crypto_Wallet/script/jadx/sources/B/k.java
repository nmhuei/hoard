package B;

import android.content.res.Resources;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public final class k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Resources f27a;
    public final Resources.Theme b;

    public k(Resources resources, Resources.Theme theme) {
        this.f27a = resources;
        this.b = theme;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || k.class != obj.getClass()) {
            return false;
        }
        k kVar = (k) obj;
        return this.f27a.equals(kVar.f27a) && Objects.equals(this.b, kVar.b);
    }

    public final int hashCode() {
        return Objects.hash(this.f27a, this.b);
    }
}
