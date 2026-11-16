package androidx.profileinstaller;

import B.l;
import F0.e;
import X.j;
import android.content.Context;
import java.util.Collections;
import java.util.List;
import p001b0.b;

/* JADX INFO: loaded from: classes.dex */
public class ProfileInstallerInitializer implements b {
    @Override // p001b0.b
    public final List a() {
        return Collections.emptyList();
    }

    @Override // p001b0.b
    public final Object b(Context context) {
        j.a(new l(this, 1, context.getApplicationContext()));
        return new e(12);
    }
}
