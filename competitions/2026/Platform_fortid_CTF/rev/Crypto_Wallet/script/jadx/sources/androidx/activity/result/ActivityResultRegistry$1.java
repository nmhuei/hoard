package androidx.activity.result;

import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.p;
import androidx.lifecycle.r;

/* JADX INFO: loaded from: classes.dex */
class ActivityResultRegistry$1 implements p {
    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        if (EnumC0088l.ON_START.equals(enumC0088l) || EnumC0088l.ON_STOP.equals(enumC0088l) || EnumC0088l.ON_DESTROY.equals(enumC0088l)) {
            throw null;
        }
    }
}
