package androidx.savedstate;

import a0.a;
import a0.c;
import a0.e;
import a0.g;
import android.os.Bundle;
import androidx.lifecycle.C0085i;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.J;
import androidx.lifecycle.L;
import androidx.lifecycle.M;
import androidx.lifecycle.SavedStateHandleController;
import androidx.lifecycle.p;
import androidx.lifecycle.r;
import androidx.lifecycle.t;
import java.lang.reflect.Constructor;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashSet;

/* JADX INFO: loaded from: classes.dex */
public final class Recreator implements p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final g f1601a;

    public Recreator(g gVar) {
        this.f1601a = gVar;
    }

    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        Object obj;
        boolean z2;
        if (enumC0088l != EnumC0088l.ON_CREATE) {
            throw new AssertionError("Next event must be ON_CREATE");
        }
        rVar.d().f(this);
        Bundle bundleC = this.f1601a.b().c("androidx.savedstate.Restarter");
        if (bundleC == null) {
            return;
        }
        ArrayList<String> stringArrayList = bundleC.getStringArrayList("classes_to_restore");
        if (stringArrayList == null) {
            throw new IllegalStateException("Bundle with restored state for the component \"androidx.savedstate.Restarter\" must contain list of strings by the key \"classes_to_restore\"");
        }
        for (String str : stringArrayList) {
            try {
                Class<? extends U> clsAsSubclass = Class.forName(str, false, Recreator.class.getClassLoader()).asSubclass(c.class);
                T0.c.d(clsAsSubclass, "{\n                Class.…class.java)\n            }");
                try {
                    Constructor declaredConstructor = clsAsSubclass.getDeclaredConstructor(null);
                    declaredConstructor.setAccessible(true);
                    try {
                        Object objNewInstance = declaredConstructor.newInstance(null);
                        T0.c.d(objNewInstance, "{\n                constr…wInstance()\n            }");
                        g gVar = this.f1601a;
                        if (!(gVar instanceof M)) {
                            throw new IllegalStateException("Internal error: OnRecreation should be registered only on components that implement ViewModelStoreOwner");
                        }
                        L lC = ((M) gVar).c();
                        e eVarB = gVar.b();
                        lC.getClass();
                        for (String str2 : new HashSet(lC.f1460a.keySet())) {
                            T0.c.e(str2, "key");
                            J j2 = (J) lC.f1460a.get(str2);
                            T0.c.b(j2);
                            t tVarD = gVar.d();
                            T0.c.e(eVarB, "registry");
                            T0.c.e(tVarD, "lifecycle");
                            HashMap map = j2.f1458a;
                            if (map == null) {
                                obj = null;
                            } else {
                                synchronized (map) {
                                    obj = j2.f1458a.get("androidx.lifecycle.savedstate.vm.tag");
                                }
                            }
                            SavedStateHandleController savedStateHandleController = (SavedStateHandleController) obj;
                            if (savedStateHandleController != null && !(z2 = savedStateHandleController.f1463a)) {
                                if (z2) {
                                    throw new IllegalStateException("Already attached to lifecycleOwner");
                                }
                                savedStateHandleController.f1463a = true;
                                tVarD.a(savedStateHandleController);
                                throw null;
                            }
                        }
                        if (!new HashSet(lC.f1460a.keySet()).isEmpty()) {
                            if (!eVarB.f884c) {
                                throw new IllegalStateException("Can not perform this action after onSaveInstanceState");
                            }
                            a aVar = (a) eVarB.f;
                            if (aVar == null) {
                                aVar = new a(eVarB);
                            }
                            eVarB.f = aVar;
                            try {
                                C0085i.class.getDeclaredConstructor(null);
                                a aVar2 = (a) eVarB.f;
                                if (aVar2 != null) {
                                    ((LinkedHashSet) aVar2.b).add(C0085i.class.getName());
                                }
                            } catch (NoSuchMethodException e2) {
                                throw new IllegalArgumentException("Class " + C0085i.class.getSimpleName() + " must have default constructor in order to be automatically recreated", e2);
                            }
                        }
                    } catch (Exception e3) {
                        throw new RuntimeException("Failed to instantiate " + str, e3);
                    }
                } catch (NoSuchMethodException e4) {
                    throw new IllegalStateException("Class " + clsAsSubclass.getSimpleName() + " must have default constructor in order to be automatically recreated", e4);
                }
            } catch (ClassNotFoundException e5) {
                throw new RuntimeException("Class " + str + " wasn't found", e5);
            }
        }
    }
}
