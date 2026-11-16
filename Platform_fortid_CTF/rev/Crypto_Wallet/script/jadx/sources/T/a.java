package T;

import androidx.fragment.app.AbstractComponentCallbacksC0075q;

/* JADX INFO: loaded from: classes.dex */
public final class a extends RuntimeException {
    public final AbstractComponentCallbacksC0075q g;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public a(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, String str) {
        super(str);
        T0.c.e(abstractComponentCallbacksC0075q, "fragment");
        this.g = abstractComponentCallbacksC0075q;
    }
}
