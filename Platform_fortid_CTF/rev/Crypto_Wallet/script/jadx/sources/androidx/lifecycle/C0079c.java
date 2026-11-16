package androidx.lifecycle;

import java.lang.reflect.Method;
import java.util.HashMap;
import java.util.Map;

/* JADX INFO: renamed from: androidx.lifecycle.c, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0079c {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final C0079c f1466c = new C0079c();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final HashMap f1467a = new HashMap();
    public final HashMap b = new HashMap();

    public static void b(HashMap map, C0078b c0078b, EnumC0088l enumC0088l, Class cls) {
        EnumC0088l enumC0088l2 = (EnumC0088l) map.get(c0078b);
        if (enumC0088l2 == null || enumC0088l == enumC0088l2) {
            if (enumC0088l2 == null) {
                map.put(c0078b, enumC0088l);
                return;
            }
            return;
        }
        throw new IllegalArgumentException("Method " + c0078b.b.getName() + " in " + cls.getName() + " already declared with different @OnLifecycleEvent value: previous value " + enumC0088l2 + ", new value " + enumC0088l);
    }

    public final C0077a a(Class cls, Method[] methodArr) {
        int i2;
        Class superclass = cls.getSuperclass();
        HashMap map = new HashMap();
        HashMap map2 = this.f1467a;
        if (superclass != null) {
            C0077a c0077aA = (C0077a) map2.get(superclass);
            if (c0077aA == null) {
                c0077aA = a(superclass, null);
            }
            map.putAll(c0077aA.b);
        }
        for (Class<?> cls2 : cls.getInterfaces()) {
            C0077a c0077aA2 = (C0077a) map2.get(cls2);
            if (c0077aA2 == null) {
                c0077aA2 = a(cls2, null);
            }
            for (Map.Entry entry : c0077aA2.b.entrySet()) {
                b(map, (C0078b) entry.getKey(), (EnumC0088l) entry.getValue(), cls);
            }
        }
        if (methodArr == null) {
            try {
                methodArr = cls.getDeclaredMethods();
            } catch (NoClassDefFoundError e2) {
                throw new IllegalArgumentException("The observer class has some methods that use newer APIs which are not available in the current OS version. Lifecycles cannot access even other methods so you should make sure that your observer classes only access framework classes that are available in your min API level OR use lifecycle:compiler annotation processor.", e2);
            }
        }
        boolean z2 = false;
        for (Method method : methodArr) {
            y yVar = (y) method.getAnnotation(y.class);
            if (yVar != null) {
                Class<?>[] parameterTypes = method.getParameterTypes();
                if (parameterTypes.length <= 0) {
                    i2 = 0;
                } else {
                    if (!r.class.isAssignableFrom(parameterTypes[0])) {
                        throw new IllegalArgumentException("invalid parameter type. Must be one and instanceof LifecycleOwner");
                    }
                    i2 = 1;
                }
                EnumC0088l enumC0088lValue = yVar.value();
                if (parameterTypes.length > 1) {
                    if (!EnumC0088l.class.isAssignableFrom(parameterTypes[1])) {
                        throw new IllegalArgumentException("invalid parameter type. second arg must be an event");
                    }
                    if (enumC0088lValue != EnumC0088l.ON_ANY) {
                        throw new IllegalArgumentException("Second arg is supported only for ON_ANY value");
                    }
                    i2 = 2;
                }
                if (parameterTypes.length > 2) {
                    throw new IllegalArgumentException("cannot have more than 2 params");
                }
                b(map, new C0078b(i2, method), enumC0088lValue, cls);
                z2 = true;
            }
        }
        C0077a c0077a = new C0077a(map);
        map2.put(cls, c0077a);
        this.b.put(cls, Boolean.valueOf(z2));
        return c0077a;
    }
}
