package androidx.fragment.app;

import android.app.Application;
import android.content.Context;
import android.content.ContextWrapper;
import android.os.Bundle;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.InterfaceC0084h;
import java.util.LinkedHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class N implements InterfaceC0084h, a0.g, androidx.lifecycle.M {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final AbstractComponentCallbacksC0075q f1305a;
    public final androidx.lifecycle.L b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public androidx.lifecycle.t f1306c = null;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public a0.f f1307d = null;

    public N(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, androidx.lifecycle.L l2) {
        this.f1305a = abstractComponentCallbacksC0075q;
        this.b = l2;
    }

    @Override // androidx.lifecycle.InterfaceC0084h
    public final V.c a() {
        Application application;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1305a;
        Context applicationContext = abstractComponentCallbacksC0075q.C().getApplicationContext();
        while (true) {
            if (!(applicationContext instanceof ContextWrapper)) {
                application = null;
                break;
            }
            if (applicationContext instanceof Application) {
                application = (Application) applicationContext;
                break;
            }
            applicationContext = ((ContextWrapper) applicationContext).getBaseContext();
        }
        V.c cVar = new V.c();
        LinkedHashMap linkedHashMap = cVar.f609a;
        if (application != null) {
            linkedHashMap.put(androidx.lifecycle.K.f1459a, application);
        }
        linkedHashMap.put(androidx.lifecycle.G.f1452a, this);
        linkedHashMap.put(androidx.lifecycle.G.b, this);
        Bundle bundle = abstractComponentCallbacksC0075q.f;
        if (bundle != null) {
            linkedHashMap.put(androidx.lifecycle.G.f1453c, bundle);
        }
        return cVar;
    }

    @Override // a0.g
    public final a0.e b() {
        f();
        return (a0.e) this.f1307d.f888c;
    }

    @Override // androidx.lifecycle.M
    public final androidx.lifecycle.L c() {
        f();
        return this.b;
    }

    @Override // androidx.lifecycle.r
    public final androidx.lifecycle.t d() {
        f();
        return this.f1306c;
    }

    public final void e(EnumC0088l enumC0088l) {
        this.f1306c.d(enumC0088l);
    }

    public final void f() {
        if (this.f1306c == null) {
            this.f1306c = new androidx.lifecycle.t(this);
            a0.f fVar = new a0.f(this);
            this.f1307d = fVar;
            fVar.a();
            androidx.lifecycle.G.a(this);
        }
    }
}
