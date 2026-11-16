package Z0;

/* JADX INFO: loaded from: classes.dex */
public abstract class c {
    public abstract e a();

    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj instanceof c) {
            return a().c(((c) obj).a());
        }
        return false;
    }

    public int hashCode() {
        return a().hashCode();
    }
}
