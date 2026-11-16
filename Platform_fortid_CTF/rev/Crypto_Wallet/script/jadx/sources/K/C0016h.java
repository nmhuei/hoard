package K;

import android.view.DisplayCutout;
import java.util.Objects;

/* JADX INFO: renamed from: K.h, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0016h {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final DisplayCutout f455a;

    public C0016h(DisplayCutout displayCutout) {
        this.f455a = displayCutout;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || C0016h.class != obj.getClass()) {
            return false;
        }
        return Objects.equals(this.f455a, ((C0016h) obj).f455a);
    }

    public final int hashCode() {
        return this.f455a.hashCode();
    }

    public final String toString() {
        return "DisplayCutoutCompat{" + this.f455a + "}";
    }
}
