package Z0;

/* JADX INFO: loaded from: classes.dex */
public abstract class e extends c {
    @Override // Z0.c
    public final e a() {
        return this;
    }

    public abstract boolean b(e eVar);

    public final boolean c(e eVar) {
        return this == eVar || b(eVar);
    }

    @Override // Z0.c
    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        return (obj instanceof c) && b(((c) obj).a());
    }

    @Override // Z0.c
    public abstract int hashCode();
}
