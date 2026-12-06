package c1;

import java.security.Permission;
import java.util.HashSet;

/* JADX INFO: loaded from: classes.dex */
public final class a extends Permission {
    public final HashSet g;

    public a(String str) {
        super(str);
        HashSet hashSet = new HashSet();
        this.g = hashSet;
        hashSet.add(str);
    }

    public final boolean equals(Object obj) {
        return (obj instanceof a) && this.g.equals(((a) obj).g);
    }

    @Override // java.security.Permission
    public final String getActions() {
        return this.g.toString();
    }

    public final int hashCode() {
        return this.g.hashCode();
    }

    @Override // java.security.Permission
    public final boolean implies(Permission permission) {
        if (!(permission instanceof a)) {
            return false;
        }
        a aVar = (a) permission;
        return getName().equals(aVar.getName()) || this.g.containsAll(aVar.g);
    }
}
