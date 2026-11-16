package H;

import java.util.List;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public final class d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public String f190a;
    public String b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public List f191c;

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof d)) {
            return false;
        }
        d dVar = (d) obj;
        return Objects.equals(this.f190a, dVar.f190a) && Objects.equals(this.b, dVar.b) && Objects.equals(this.f191c, dVar.f191c);
    }

    public final int hashCode() {
        return Objects.hash(this.f190a, this.b, this.f191c);
    }
}
