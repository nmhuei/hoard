// IL code: Login-page
.class private auto ansi '<Module>'
{
} // end of class <Module>

.class private auto ansi sealed beforefieldinit '<>f__AnonymousType0`1'<'<capability>j__TPar'>
	extends [System.Runtime]System.Object
{
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	// Fields
	.field private initonly !'<capability>j__TPar' '<capability>i__Field'
	.custom instance void [System.Runtime]System.Diagnostics.DebuggerBrowsableAttribute::.ctor(valuetype [System.Runtime]System.Diagnostics.DebuggerBrowsableState) = (
		01 00 00 00 00 00 00 00
	)

	// Methods
	.method public hidebysig specialname 
		instance !'<capability>j__TPar' get_capability () cil managed 
	{
		// Method begins at RVA 0x2050
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_0006: ret
	} // end of method '<>f__AnonymousType0`1'::get_capability

	.method public hidebysig specialname rtspecialname 
		instance void .ctor (
			!'<capability>j__TPar' capability
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2058
		// Header size: 1
		// Code size: 14 (0xe)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call instance void [System.Runtime]System.Object::.ctor()
		IL_0006: ldarg.0
		IL_0007: ldarg.1
		IL_0008: stfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_000d: ret
	} // end of method '<>f__AnonymousType0`1'::.ctor

	.method public hidebysig virtual 
		instance bool Equals (
			object 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2068
		// Header size: 12
		// Code size: 41 (0x29)
		.maxstack 3
		.locals init (
			[0] class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>
		)

		IL_0000: ldarg.1
		IL_0001: isinst class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>
		IL_0006: stloc.0
		IL_0007: ldarg.0
		IL_0008: ldloc.0
		IL_0009: beq.s IL_0027

		IL_000b: ldloc.0
		IL_000c: brfalse.s IL_0025

		IL_000e: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<!'<capability>j__TPar'>::get_Default()
		IL_0013: ldarg.0
		IL_0014: ldfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_0019: ldloc.0
		IL_001a: ldfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_001f: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<!'<capability>j__TPar'>::Equals(!0, !0)
		IL_0024: ret

		IL_0025: ldc.i4.0
		IL_0026: ret

		IL_0027: ldc.i4.1
		IL_0028: ret
	} // end of method '<>f__AnonymousType0`1'::Equals

	.method public hidebysig virtual 
		instance int32 GetHashCode () cil managed 
	{
		.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x209d
		// Header size: 1
		// Code size: 29 (0x1d)
		.maxstack 8

		IL_0000: ldc.i4 1674640442
		IL_0005: ldc.i4 -1521134295
		IL_000a: mul
		IL_000b: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<!'<capability>j__TPar'>::get_Default()
		IL_0010: ldarg.0
		IL_0011: ldfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_0016: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<!'<capability>j__TPar'>::GetHashCode(!0)
		IL_001b: add
		IL_001c: ret
	} // end of method '<>f__AnonymousType0`1'::GetHashCode

	.method public hidebysig virtual 
		instance string ToString () cil managed 
	{
		.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
			01 00 00 00
		)
		.param [0]
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
		// Method begins at RVA 0x20bc
		// Header size: 12
		// Code size: 58 (0x3a)
		.maxstack 7
		.locals init (
			[0] !'<capability>j__TPar'
		)

		IL_0000: ldnull
		IL_0001: ldstr "{{ capability = {0} }}"
		IL_0006: ldc.i4.1
		IL_0007: newarr [System.Runtime]System.Object
		IL_000c: dup
		IL_000d: ldc.i4.0
		IL_000e: ldarg.0
		IL_000f: ldfld !0 class '<>f__AnonymousType0`1'<!'<capability>j__TPar'>::'<capability>i__Field'
		IL_0014: stloc.0
		IL_0015: ldloca.s 0
		IL_0017: dup
		IL_0018: ldobj !'<capability>j__TPar'
		IL_001d: box !'<capability>j__TPar'
		IL_0022: brtrue.s IL_0028

		IL_0024: pop
		IL_0025: ldnull
		IL_0026: br.s IL_0033

		IL_0028: constrained. !'<capability>j__TPar'
		IL_002e: callvirt instance string [System.Runtime]System.Object::ToString()

		IL_0033: stelem.ref
		IL_0034: call string [System.Runtime]System.String::Format(class [System.Runtime]System.IFormatProvider, string, object[])
		IL_0039: ret
	} // end of method '<>f__AnonymousType0`1'::ToString

	// Properties
	.property instance !'<capability>j__TPar' capability()
	{
		.get instance !0 '<>f__AnonymousType0`1'::get_capability()
	}

} // end of class <>f__AnonymousType0`1

.class public auto ansi beforefieldinit Program
	extends [System.Runtime]System.Object
{
	// Nested Types
	.class nested private auto ansi sealed beforefieldinit '<<<Main>$>g__SignInAs|0_2>d'
		extends [System.Runtime]System.ValueType
		implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Fields
		.field public int32 '<>1__state'
		.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>t__builder'
		.field public string role
		.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
		.field private string '<name>5__2'
		.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter '<>u__1'

		// Methods
		.method private final hidebysig newslot virtual 
			instance void MoveNext () cil managed 
		{
			.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
			// Method begins at RVA 0x2be8
			// Header size: 12
			// Code size: 321 (0x141)
			.maxstack 4
			.locals init (
				[0] int32,
				[1] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
				[2] class [System.Collections]System.Collections.Generic.List`1<class [System.Security.Claims]System.Security.Claims.Claim>,
				[3] class [System.Security.Claims]System.Security.Claims.ClaimsIdentity,
				[4] class [System.Security.Claims]System.Security.Claims.ClaimsPrincipal,
				[5] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter,
				[6] valuetype [System.Runtime]System.Nullable`1<int32>,
				[7] class [System.Runtime]System.Exception
			)

			IL_0000: ldarg.0
			IL_0001: ldfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'
			IL_0006: stloc.0
			.try
			{
				IL_0007: ldloc.0
				IL_0008: brfalse IL_00bd

				IL_000d: ldarg.0
				IL_000e: ldarg.0
				IL_000f: ldfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::role
				IL_0014: ldstr "admin"
				IL_0019: call bool [System.Runtime]System.String::op_Equality(string, string)
				IL_001e: brtrue.s IL_0027

				IL_0020: ldstr "victim"
				IL_0025: br.s IL_002c

				IL_0027: ldstr "admin"

				IL_002c: stfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::'<name>5__2'
				IL_0031: newobj instance void class [System.Collections]System.Collections.Generic.List`1<class [System.Security.Claims]System.Security.Claims.Claim>::.ctor()
				IL_0036: dup
				IL_0037: ldstr "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name"
				IL_003c: ldarg.0
				IL_003d: ldfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::'<name>5__2'
				IL_0042: newobj instance void [System.Security.Claims]System.Security.Claims.Claim::.ctor(string, string)
				IL_0047: callvirt instance void class [System.Collections]System.Collections.Generic.List`1<class [System.Security.Claims]System.Security.Claims.Claim>::Add(!0)
				IL_004c: dup
				IL_004d: ldstr "http://schemas.microsoft.com/ws/2008/06/identity/claims/role"
				IL_0052: ldarg.0
				IL_0053: ldfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::role
				IL_0058: newobj instance void [System.Security.Claims]System.Security.Claims.Claim::.ctor(string, string)
				IL_005d: callvirt instance void class [System.Collections]System.Collections.Generic.List`1<class [System.Security.Claims]System.Security.Claims.Claim>::Add(!0)
				IL_0062: stloc.2
				IL_0063: ldloc.2
				IL_0064: ldstr "Cookies"
				IL_0069: newobj instance void [System.Security.Claims]System.Security.Claims.ClaimsIdentity::.ctor(class [System.Runtime]System.Collections.Generic.IEnumerable`1<class [System.Security.Claims]System.Security.Claims.Claim>, string)
				IL_006e: stloc.3
				IL_006f: ldloc.3
				IL_0070: newobj instance void [System.Security.Claims]System.Security.Claims.ClaimsPrincipal::.ctor(class [System.Runtime]System.Security.Principal.IIdentity)
				IL_0075: stloc.s 4
				IL_0077: ldarg.0
				IL_0078: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<<<Main>$>g__SignInAs|0_2>d'::ctx
				IL_007d: ldstr "Cookies"
				IL_0082: ldloc.s 4
				IL_0084: call class [System.Runtime]System.Threading.Tasks.Task [Microsoft.AspNetCore.Authentication.Abstractions]Microsoft.AspNetCore.Authentication.AuthenticationHttpContextExtensions::SignInAsync(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, string, class [System.Security.Claims]System.Security.Claims.ClaimsPrincipal)
				IL_0089: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter [System.Runtime]System.Threading.Tasks.Task::GetAwaiter()
				IL_008e: stloc.s 5
				IL_0090: ldloca.s 5
				IL_0092: call instance bool [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::get_IsCompleted()
				IL_0097: brtrue.s IL_00da

				IL_0099: ldarg.0
				IL_009a: ldc.i4.0
				IL_009b: dup
				IL_009c: stloc.0
				IL_009d: stfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'
				IL_00a2: ldarg.0
				IL_00a3: ldloc.s 5
				IL_00a5: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>u__1'
				IL_00aa: ldarg.0
				IL_00ab: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
				IL_00b0: ldloca.s 5
				IL_00b2: ldarg.0
				IL_00b3: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter, valuetype Program/'<<<Main>$>g__SignInAs|0_2>d'>(!!0&, !!1&)
				IL_00b8: leave IL_0140

				IL_00bd: ldarg.0
				IL_00be: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>u__1'
				IL_00c3: stloc.s 5
				IL_00c5: ldarg.0
				IL_00c6: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>u__1'
				IL_00cb: initobj [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter
				IL_00d1: ldarg.0
				IL_00d2: ldc.i4.m1
				IL_00d3: dup
				IL_00d4: stloc.0
				IL_00d5: stfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'

				IL_00da: ldloca.s 5
				IL_00dc: call instance void [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::GetResult()
				IL_00e1: ldstr "signed in as "
				IL_00e6: ldarg.0
				IL_00e7: ldfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::'<name>5__2'
				IL_00ec: call string [System.Runtime]System.String::Concat(string, string)
				IL_00f1: ldnull
				IL_00f2: ldnull
				IL_00f3: ldloca.s 6
				IL_00f5: initobj valuetype [System.Runtime]System.Nullable`1<int32>
				IL_00fb: ldloc.s 6
				IL_00fd: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
				IL_0102: stloc.1
				IL_0103: leave.s IL_0125
			} // end .try
			catch [System.Runtime]System.Exception
			{
				IL_0105: stloc.s 7
				IL_0107: ldarg.0
				IL_0108: ldc.i4.s -2
				IL_010a: stfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'
				IL_010f: ldarg.0
				IL_0110: ldnull
				IL_0111: stfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::'<name>5__2'
				IL_0116: ldarg.0
				IL_0117: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
				IL_011c: ldloc.s 7
				IL_011e: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetException(class [System.Runtime]System.Exception)
				IL_0123: leave.s IL_0140
			} // end handler

			IL_0125: ldarg.0
			IL_0126: ldc.i4.s -2
			IL_0128: stfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'
			IL_012d: ldarg.0
			IL_012e: ldnull
			IL_012f: stfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::'<name>5__2'
			IL_0134: ldarg.0
			IL_0135: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
			IL_013a: ldloc.1
			IL_013b: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetResult(!0)

			IL_0140: ret
		} // end of method '<<<Main>$>g__SignInAs|0_2>d'::MoveNext

		.method private final hidebysig newslot virtual 
			instance void SetStateMachine (
				class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
				01 00 00 00
			)
			.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x2d48
			// Header size: 1
			// Code size: 13 (0xd)
			.maxstack 8

			IL_0000: ldarg.0
			IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
			IL_0006: ldarg.1
			IL_0007: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
			IL_000c: ret
		} // end of method '<<<Main>$>g__SignInAs|0_2>d'::SetStateMachine

	} // end of class <<<Main>$>g__SignInAs|0_2>d

	.class nested private auto ansi sealed serializable beforefieldinit '<>c'
		extends [System.Runtime]System.Object
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Nested Types
		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__0_4>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>t__builder'
			.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection> '<>u__1'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>u__2'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x33a4
				// Header size: 12
				// Code size: 283 (0x11b)
				.maxstack 3
				.locals init (
					[0] int32,
					[1] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[2] class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection,
					[3] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>,
					[4] valuetype [System.Runtime]System.Threading.CancellationToken,
					[5] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[6] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>,
					[7] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
				IL_0006: stloc.0
				.try
				{
					IL_0007: ldloc.0
					IL_0008: brfalse.s IL_005d

					IL_000a: ldloc.0
					IL_000b: ldc.i4.1
					IL_000c: beq IL_00c2

					IL_0011: ldarg.0
					IL_0012: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c'/'<<<Main>$>b__0_4>d'::ctx
					IL_0017: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_001c: ldloca.s 4
					IL_001e: initobj [System.Runtime]System.Threading.CancellationToken
					IL_0024: ldloc.s 4
					IL_0026: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection> [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::ReadFormAsync(valuetype [System.Runtime]System.Threading.CancellationToken)
					IL_002b: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>::GetAwaiter()
					IL_0030: stloc.3
					IL_0031: ldloca.s 3
					IL_0033: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>::get_IsCompleted()
					IL_0038: brtrue.s IL_0079

					IL_003a: ldarg.0
					IL_003b: ldc.i4.0
					IL_003c: dup
					IL_003d: stloc.0
					IL_003e: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
					IL_0043: ldarg.0
					IL_0044: ldloc.3
					IL_0045: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__1'
					IL_004a: ldarg.0
					IL_004b: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
					IL_0050: ldloca.s 3
					IL_0052: ldarg.0
					IL_0053: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>, valuetype Program/'<>c'/'<<<Main>$>b__0_4>d'>(!!0&, !!1&)
					IL_0058: leave IL_011a

					IL_005d: ldarg.0
					IL_005e: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__1'
					IL_0063: stloc.3
					IL_0064: ldarg.0
					IL_0065: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__1'
					IL_006a: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>
					IL_0070: ldarg.0
					IL_0071: ldc.i4.m1
					IL_0072: dup
					IL_0073: stloc.0
					IL_0074: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'

					IL_0079: ldloca.s 3
					IL_007b: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IFormCollection>::GetResult()
					IL_0080: stloc.2
					IL_0081: ldarg.0
					IL_0082: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c'/'<<<Main>$>b__0_4>d'::ctx
					IL_0087: ldstr "user"
					IL_008c: call class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program::'<<Main>$>g__SignInAs|0_2'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, string)
					IL_0091: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::GetAwaiter()
					IL_0096: stloc.s 6
					IL_0098: ldloca.s 6
					IL_009a: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_IsCompleted()
					IL_009f: brtrue.s IL_00df

					IL_00a1: ldarg.0
					IL_00a2: ldc.i4.1
					IL_00a3: dup
					IL_00a4: stloc.0
					IL_00a5: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
					IL_00aa: ldarg.0
					IL_00ab: ldloc.s 6
					IL_00ad: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__2'
					IL_00b2: ldarg.0
					IL_00b3: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
					IL_00b8: ldloca.s 6
					IL_00ba: ldarg.0
					IL_00bb: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>, valuetype Program/'<>c'/'<<<Main>$>b__0_4>d'>(!!0&, !!1&)
					IL_00c0: leave.s IL_011a

					IL_00c2: ldarg.0
					IL_00c3: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__2'
					IL_00c8: stloc.s 6
					IL_00ca: ldarg.0
					IL_00cb: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>u__2'
					IL_00d0: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>
					IL_00d6: ldarg.0
					IL_00d7: ldc.i4.m1
					IL_00d8: dup
					IL_00d9: stloc.0
					IL_00da: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'

					IL_00df: ldloca.s 6
					IL_00e1: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::GetResult()
					IL_00e6: stloc.s 5
					IL_00e8: ldloc.s 5
					IL_00ea: stloc.1
					IL_00eb: leave.s IL_0106
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_00ed: stloc.s 7
					IL_00ef: ldarg.0
					IL_00f0: ldc.i4.s -2
					IL_00f2: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
					IL_00f7: ldarg.0
					IL_00f8: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
					IL_00fd: ldloc.s 7
					IL_00ff: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetException(class [System.Runtime]System.Exception)
					IL_0104: leave.s IL_011a
				} // end handler

				IL_0106: ldarg.0
				IL_0107: ldc.i4.s -2
				IL_0109: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
				IL_010e: ldarg.0
				IL_010f: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
				IL_0114: ldloc.1
				IL_0115: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetResult(!0)

				IL_011a: ret
			} // end of method '<<<Main>$>b__0_4>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x34dc
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__0_4>d'::SetStateMachine

		} // end of class <<<Main>$>b__0_4>d

		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__0_5>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder '<>t__builder'
			.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter '<>u__1'

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x34ec
				// Header size: 12
				// Code size: 153 (0x99)
				.maxstack 3
				.locals init (
					[0] int32,
					[1] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter,
					[2] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'
				IL_0006: stloc.0
				.try
				{
					IL_0007: ldloc.0
					IL_0008: brfalse.s IL_0049

					IL_000a: ldarg.0
					IL_000b: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c'/'<<<Main>$>b__0_5>d'::ctx
					IL_0010: ldstr "Cookies"
					IL_0015: call class [System.Runtime]System.Threading.Tasks.Task [Microsoft.AspNetCore.Authentication.Abstractions]Microsoft.AspNetCore.Authentication.AuthenticationHttpContextExtensions::SignOutAsync(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, string)
					IL_001a: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter [System.Runtime]System.Threading.Tasks.Task::GetAwaiter()
					IL_001f: stloc.1
					IL_0020: ldloca.s 1
					IL_0022: call instance bool [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::get_IsCompleted()
					IL_0027: brtrue.s IL_0065

					IL_0029: ldarg.0
					IL_002a: ldc.i4.0
					IL_002b: dup
					IL_002c: stloc.0
					IL_002d: stfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'
					IL_0032: ldarg.0
					IL_0033: ldloc.1
					IL_0034: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>u__1'
					IL_0039: ldarg.0
					IL_003a: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
					IL_003f: ldloca.s 1
					IL_0041: ldarg.0
					IL_0042: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter, valuetype Program/'<>c'/'<<<Main>$>b__0_5>d'>(!!0&, !!1&)
					IL_0047: leave.s IL_0098

					IL_0049: ldarg.0
					IL_004a: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>u__1'
					IL_004f: stloc.1
					IL_0050: ldarg.0
					IL_0051: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>u__1'
					IL_0056: initobj [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter
					IL_005c: ldarg.0
					IL_005d: ldc.i4.m1
					IL_005e: dup
					IL_005f: stloc.0
					IL_0060: stfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'

					IL_0065: ldloca.s 1
					IL_0067: call instance void [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::GetResult()
					IL_006c: leave.s IL_0085
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_006e: stloc.2
					IL_006f: ldarg.0
					IL_0070: ldc.i4.s -2
					IL_0072: stfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'
					IL_0077: ldarg.0
					IL_0078: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
					IL_007d: ldloc.2
					IL_007e: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetException(class [System.Runtime]System.Exception)
					IL_0083: leave.s IL_0098
				} // end handler

				IL_0085: ldarg.0
				IL_0086: ldc.i4.s -2
				IL_0088: stfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'
				IL_008d: ldarg.0
				IL_008e: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
				IL_0093: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetResult()

				IL_0098: ret
			} // end of method '<<<Main>$>b__0_5>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x35a4
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__0_5>d'::SetStateMachine

		} // end of class <<<Main>$>b__0_5>d


		// Fields
		.field public static initonly class Program/'<>c' '<>9'
		.field public static class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions> '<>9__0_0'
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 02 00 00 00 00 01 00 00
		)
		.field public static class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder> '<>9__0_19'
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 02 00 00 00 00 01 00 00
		)
		.field public static class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions> '<>9__0_1'
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 02 00 00 00 00 01 00 00
		)
		.field public static class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>> '<>9__0_4'
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 04 00 00 00 00 01 00 00 00 00
		)
		.field public static class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.RequestDelegate '<>9__0_5'
		.field public static class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>9__0_6'
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 03 00 00 00 00 01 00 00 00
		)

		// Methods
		.method private hidebysig specialname rtspecialname static 
			void .cctor () cil managed 
		{
			// Method begins at RVA 0x2d56
			// Header size: 1
			// Code size: 11 (0xb)
			.maxstack 8

			IL_0000: newobj instance void Program/'<>c'::.ctor()
			IL_0005: stsfld class Program/'<>c' Program/'<>c'::'<>9'
			IL_000a: ret
		} // end of method '<>c'::.cctor

		.method public hidebysig specialname rtspecialname 
			instance void .ctor () cil managed 
		{
			// Method begins at RVA 0x2d62
			// Header size: 1
			// Code size: 7 (0x7)
			.maxstack 8

			IL_0000: ldarg.0
			IL_0001: call instance void [System.Runtime]System.Object::.ctor()
			IL_0006: ret
		} // end of method '<>c'::.ctor

		.method assembly hidebysig 
			instance void '<<Main>$>b__0_0' (
				class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions options
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x2d6c
			// Header size: 12
			// Code size: 68 (0x44)
			.maxstack 2

			IL_0000: ldarg.1
			IL_0001: ldstr "/login"
			IL_0006: call valuetype [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString::op_Implicit(string)
			IL_000b: callvirt instance void [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions::set_LoginPath(valuetype [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString)
			IL_0010: ldarg.1
			IL_0011: ldstr "/logout"
			IL_0016: call valuetype [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString::op_Implicit(string)
			IL_001b: callvirt instance void [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions::set_LogoutPath(valuetype [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.PathString)
			IL_0020: ldarg.1
			IL_0021: ldstr "ReturnUrl"
			IL_0026: callvirt instance void [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions::set_ReturnUrlParameter(string)
			IL_002b: ldarg.1
			IL_002c: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.CookieBuilder [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions::get_Cookie()
			IL_0031: ldc.i4.1
			IL_0032: callvirt instance void [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.CookieBuilder::set_HttpOnly(bool)
			IL_0037: ldarg.1
			IL_0038: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.CookieBuilder [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions::get_Cookie()
			IL_003d: ldc.i4.1
			IL_003e: callvirt instance void [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.CookieBuilder::set_SameSite(valuetype [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.SameSiteMode)
			IL_0043: ret
		} // end of method '<>c'::'<<Main>$>b__0_0'

		.method assembly hidebysig 
			instance void '<<Main>$>b__0_1' (
				class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions o
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x2dbc
			// Header size: 1
			// Code size: 43 (0x2b)
			.maxstack 8

			IL_0000: ldarg.1
			IL_0001: ldstr "AdminOnly"
			IL_0006: ldsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder> Program/'<>c'::'<>9__0_19'
			IL_000b: dup
			IL_000c: brtrue.s IL_0025

			IL_000e: pop
			IL_000f: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
			IL_0014: ldftn instance void Program/'<>c'::'<<Main>$>b__0_19'(class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder)
			IL_001a: newobj instance void class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder>::.ctor(object, native int)
			IL_001f: dup
			IL_0020: stsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder> Program/'<>c'::'<>9__0_19'

			IL_0025: callvirt instance void [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions::AddPolicy(string, class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder>)
			IL_002a: ret
		} // end of method '<>c'::'<<Main>$>b__0_1'

		.method assembly hidebysig 
			instance void '<<Main>$>b__0_19' (
				class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder p
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x2de8
			// Header size: 1
			// Code size: 27 (0x1b)
			.maxstack 8

			IL_0000: ldarg.1
			IL_0001: ldstr "http://schemas.microsoft.com/ws/2008/06/identity/claims/role"
			IL_0006: ldc.i4.1
			IL_0007: newarr [System.Runtime]System.String
			IL_000c: dup
			IL_000d: ldc.i4.0
			IL_000e: ldstr "admin"
			IL_0013: stelem.ref
			IL_0014: callvirt instance class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationPolicyBuilder::RequireClaim(string, string[])
			IL_0019: pop
			IL_001a: ret
		} // end of method '<>c'::'<<Main>$>b__0_19'

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<<Main>$>b__0_4' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 1e 50 72 6f 67 72 61 6d 2b 3c 3e 63 2b 3c
				3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 30 5f 34 3e
				64 00 00
			)
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x2e04
			// Header size: 12
			// Code size: 55 (0x37)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c'/'<<<Main>$>b__0_4>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.1
			IL_000f: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c'/'<<<Main>$>b__0_4>d'::ctx
			IL_0014: ldloca.s 0
			IL_0016: ldc.i4.m1
			IL_0017: stfld int32 Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>1__state'
			IL_001c: ldloca.s 0
			IL_001e: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
			IL_0023: ldloca.s 0
			IL_0025: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Start<valuetype Program/'<>c'/'<<<Main>$>b__0_4>d'>(!!0&)
			IL_002a: ldloca.s 0
			IL_002c: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'/'<<<Main>$>b__0_4>d'::'<>t__builder'
			IL_0031: call instance class [System.Runtime]System.Threading.Tasks.Task`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_Task()
			IL_0036: ret
		} // end of method '<>c'::'<<Main>$>b__0_4'

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task '<<Main>$>b__0_5' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 1e 50 72 6f 67 72 61 6d 2b 3c 3e 63 2b 3c
				3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 30 5f 35 3e
				64 00 00
			)
			// Method begins at RVA 0x2e48
			// Header size: 12
			// Code size: 55 (0x37)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c'/'<<<Main>$>b__0_5>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.1
			IL_000f: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c'/'<<<Main>$>b__0_5>d'::ctx
			IL_0014: ldloca.s 0
			IL_0016: ldc.i4.m1
			IL_0017: stfld int32 Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>1__state'
			IL_001c: ldloca.s 0
			IL_001e: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
			IL_0023: ldloca.s 0
			IL_0025: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Start<valuetype Program/'<>c'/'<<<Main>$>b__0_5>d'>(!!0&)
			IL_002a: ldloca.s 0
			IL_002c: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c'/'<<<Main>$>b__0_5>d'::'<>t__builder'
			IL_0031: call instance class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::get_Task()
			IL_0036: ret
		} // end of method '<>c'::'<<Main>$>b__0_5'

		.method assembly hidebysig 
			instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult '<<Main>$>b__0_6' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x2e8c
			// Header size: 12
			// Code size: 171 (0xab)
			.maxstack 4
			.locals init (
				[0] string,
				[1] string,
				[2] valuetype [System.Runtime]System.Nullable`1<bool>,
				[3] valuetype [System.Runtime]System.Nullable`1<int32>
			)

			IL_0000: ldarg.1
			IL_0001: callvirt instance class [System.Security.Claims]System.Security.Claims.ClaimsPrincipal [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_User()
			IL_0006: dup
			IL_0007: brtrue.s IL_000d

			IL_0009: pop
			IL_000a: ldc.i4.1
			IL_000b: br.s IL_0036

			IL_000d: callvirt instance class [System.Runtime]System.Security.Principal.IIdentity [System.Security.Claims]System.Security.Claims.ClaimsPrincipal::get_Identity()
			IL_0012: dup
			IL_0013: brtrue.s IL_0021

			IL_0015: pop
			IL_0016: ldloca.s 2
			IL_0018: initobj valuetype [System.Runtime]System.Nullable`1<bool>
			IL_001e: ldloc.2
			IL_001f: br.s IL_002b

			IL_0021: callvirt instance bool [System.Runtime]System.Security.Principal.IIdentity::get_IsAuthenticated()
			IL_0026: newobj instance void valuetype [System.Runtime]System.Nullable`1<bool>::.ctor(!0)

			IL_002b: stloc.2
			IL_002c: ldloca.s 2
			IL_002e: call instance !0 valuetype [System.Runtime]System.Nullable`1<bool>::GetValueOrDefault()
			IL_0033: ldc.i4.0
			IL_0034: ceq

			IL_0036: brfalse.s IL_004e

			IL_0038: ldstr "anonymous"
			IL_003d: ldnull
			IL_003e: ldnull
			IL_003f: ldloca.s 3
			IL_0041: initobj valuetype [System.Runtime]System.Nullable`1<int32>
			IL_0047: ldloc.3
			IL_0048: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
			IL_004d: ret

			IL_004e: ldarg.1
			IL_004f: callvirt instance class [System.Security.Claims]System.Security.Claims.ClaimsPrincipal [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_User()
			IL_0054: callvirt instance class [System.Runtime]System.Security.Principal.IIdentity [System.Security.Claims]System.Security.Claims.ClaimsPrincipal::get_Identity()
			IL_0059: callvirt instance string [System.Runtime]System.Security.Principal.IIdentity::get_Name()
			IL_005e: dup
			IL_005f: brtrue.s IL_0067

			IL_0061: pop
			IL_0062: ldstr "?"

			IL_0067: stloc.0
			IL_0068: ldarg.1
			IL_0069: callvirt instance class [System.Security.Claims]System.Security.Claims.ClaimsPrincipal [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_User()
			IL_006e: ldstr "http://schemas.microsoft.com/ws/2008/06/identity/claims/role"
			IL_0073: callvirt instance class [System.Security.Claims]System.Security.Claims.Claim [System.Security.Claims]System.Security.Claims.ClaimsPrincipal::FindFirst(string)
			IL_0078: dup
			IL_0079: brtrue.s IL_007f

			IL_007b: pop
			IL_007c: ldnull
			IL_007d: br.s IL_0084

			IL_007f: call instance string [System.Security.Claims]System.Security.Claims.Claim::get_Value()

			IL_0084: dup
			IL_0085: brtrue.s IL_008d

			IL_0087: pop
			IL_0088: ldstr "user"

			IL_008d: stloc.1
			IL_008e: ldloc.0
			IL_008f: ldstr ":"
			IL_0094: ldloc.1
			IL_0095: call string [System.Runtime]System.String::Concat(string, string, string)
			IL_009a: ldnull
			IL_009b: ldnull
			IL_009c: ldloca.s 3
			IL_009e: initobj valuetype [System.Runtime]System.Nullable`1<int32>
			IL_00a4: ldloc.3
			IL_00a5: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
			IL_00aa: ret
		} // end of method '<>c'::'<<Main>$>b__0_6'

	} // end of class <>c

	.class nested private auto ansi sealed beforefieldinit '<>c__DisplayClass0_0'
		extends [System.Runtime]System.Object
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Nested Types
		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__15>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>t__builder'
			.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			.field public class Program/'<>c__DisplayClass0_0' '<>4__this'
			.field private class [System.Runtime]System.IO.StreamReader '<reader>5__2'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> '<>u__1'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x35b4
				// Header size: 12
				// Code size: 490 (0x1ea)
				.maxstack 4
				.locals init (
					[0] int32,
					[1] class Program/'<>c__DisplayClass0_0',
					[2] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[3] string,
					[4] string,
					[5] string,
					[6] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>,
					[7] valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues,
					[8] valuetype [System.Runtime]System.Nullable`1<int32>,
					[9] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'
				IL_0006: stloc.0
				IL_0007: ldarg.0
				IL_0008: ldfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>4__this'
				IL_000d: stloc.1
				.try
				{
					IL_000e: ldloc.0
					IL_000f: brfalse.s IL_002c

					IL_0011: ldarg.0
					IL_0012: ldarg.0
					IL_0013: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::ctx
					IL_0018: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_001d: callvirt instance class [System.Runtime]System.IO.Stream [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Body()
					IL_0022: newobj instance void [System.Runtime]System.IO.StreamReader::.ctor(class [System.Runtime]System.IO.Stream)
					IL_0027: stfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'

					IL_002c: nop
					.try
					{
						IL_002d: ldloc.0
						IL_002e: brfalse.s IL_006f

						IL_0030: ldarg.0
						IL_0031: ldfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'
						IL_0036: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<string> [System.Runtime]System.IO.TextReader::ReadToEndAsync()
						IL_003b: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<string>::GetAwaiter()
						IL_0040: stloc.s 6
						IL_0042: ldloca.s 6
						IL_0044: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::get_IsCompleted()
						IL_0049: brtrue.s IL_008c

						IL_004b: ldarg.0
						IL_004c: ldc.i4.0
						IL_004d: dup
						IL_004e: stloc.0
						IL_004f: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'
						IL_0054: ldarg.0
						IL_0055: ldloc.s 6
						IL_0057: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>u__1'
						IL_005c: ldarg.0
						IL_005d: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
						IL_0062: ldloca.s 6
						IL_0064: ldarg.0
						IL_0065: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'>(!!0&, !!1&)
						IL_006a: leave IL_01e9

						IL_006f: ldarg.0
						IL_0070: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>u__1'
						IL_0075: stloc.s 6
						IL_0077: ldarg.0
						IL_0078: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>u__1'
						IL_007d: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>
						IL_0083: ldarg.0
						IL_0084: ldc.i4.m1
						IL_0085: dup
						IL_0086: stloc.0
						IL_0087: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'

						IL_008c: ldloca.s 6
						IL_008e: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::GetResult()
						IL_0093: stloc.s 5
						IL_0095: ldloc.s 5
						IL_0097: callvirt instance string [System.Runtime]System.String::Trim()
						IL_009c: stloc.3
						IL_009d: ldloc.3
						IL_009e: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
						IL_00a3: brtrue.s IL_00a8

						IL_00a5: ldloc.3
						IL_00a6: br.s IL_00d1

						IL_00a8: ldarg.0
						IL_00a9: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::ctx
						IL_00ae: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
						IL_00b3: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
						IL_00b8: ldstr "url"
						IL_00bd: callvirt instance valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::get_Item(string)
						IL_00c2: stloc.s 7
						IL_00c4: ldloca.s 7
						IL_00c6: constrained. [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues
						IL_00cc: callvirt instance string [System.Runtime]System.Object::ToString()

						IL_00d1: stloc.s 4
						IL_00d3: ldloc.s 4
						IL_00d5: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
						IL_00da: brfalse.s IL_00ec

						IL_00dc: ldstr "missing url"
						IL_00e1: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
						IL_00e6: stloc.2
						IL_00e7: leave IL_01ce

						IL_00ec: ldloc.s 4
						IL_00ee: callvirt instance int32 [System.Runtime]System.String::get_Length()
						IL_00f3: ldc.i4 2048
						IL_00f8: ble.s IL_010a

						IL_00fa: ldstr "url too long"
						IL_00ff: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
						IL_0104: stloc.2
						IL_0105: leave IL_01ce

						IL_010a: ldloc.s 4
						IL_010c: ldc.i4.s 13
						IL_010e: callvirt instance bool [System.Runtime]System.String::Contains(char)
						IL_0113: brtrue.s IL_012b

						IL_0115: ldloc.s 4
						IL_0117: ldc.i4.s 10
						IL_0119: callvirt instance bool [System.Runtime]System.String::Contains(char)
						IL_011e: brtrue.s IL_012b

						IL_0120: ldloc.s 4
						IL_0122: ldc.i4.s 35
						IL_0124: callvirt instance bool [System.Runtime]System.String::Contains(char)
						IL_0129: brfalse.s IL_013b

						IL_012b: ldstr "invalid url"
						IL_0130: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
						IL_0135: stloc.2
						IL_0136: leave IL_01ce

						IL_013b: ldloc.s 4
						IL_013d: ldc.i4.s 47
						IL_013f: callvirt instance bool [System.Runtime]System.String::StartsWith(char)
						IL_0144: brtrue.s IL_0154

						IL_0146: ldstr "/"
						IL_014b: ldloc.s 4
						IL_014d: call string [System.Runtime]System.String::Concat(string, string)
						IL_0152: stloc.s 4

						IL_0154: ldloc.s 4
						IL_0156: ldstr "//"
						IL_015b: ldc.i4.4
						IL_015c: callvirt instance bool [System.Runtime]System.String::StartsWith(string, valuetype [System.Runtime]System.StringComparison)
						IL_0161: brfalse.s IL_0170

						IL_0163: ldstr "same-origin path required"
						IL_0168: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
						IL_016d: stloc.2
						IL_016e: leave.s IL_01ce

						IL_0170: ldloc.1
						IL_0171: ldfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string> Program/'<>c__DisplayClass0_0'::submitQueue
						IL_0176: ldloc.s 4
						IL_0178: callvirt instance void class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string>::Enqueue(!0)
						IL_017d: ldstr "queued"
						IL_0182: ldnull
						IL_0183: ldnull
						IL_0184: ldloca.s 8
						IL_0186: initobj valuetype [System.Runtime]System.Nullable`1<int32>
						IL_018c: ldloc.s 8
						IL_018e: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
						IL_0193: stloc.2
						IL_0194: leave.s IL_01ce
					} // end .try
					finally
					{
						IL_0196: ldloc.0
						IL_0197: ldc.i4.0
						IL_0198: bge.s IL_01ad

						IL_019a: ldarg.0
						IL_019b: ldfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'
						IL_01a0: brfalse.s IL_01ad

						IL_01a2: ldarg.0
						IL_01a3: ldfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'
						IL_01a8: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

						IL_01ad: endfinally
					} // end handler
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_01ae: stloc.s 9
					IL_01b0: ldarg.0
					IL_01b1: ldc.i4.s -2
					IL_01b3: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'
					IL_01b8: ldarg.0
					IL_01b9: ldnull
					IL_01ba: stfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'
					IL_01bf: ldarg.0
					IL_01c0: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
					IL_01c5: ldloc.s 9
					IL_01c7: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetException(class [System.Runtime]System.Exception)
					IL_01cc: leave.s IL_01e9
				} // end handler

				IL_01ce: ldarg.0
				IL_01cf: ldc.i4.s -2
				IL_01d1: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'
				IL_01d6: ldarg.0
				IL_01d7: ldnull
				IL_01d8: stfld class [System.Runtime]System.IO.StreamReader Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<reader>5__2'
				IL_01dd: ldarg.0
				IL_01de: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
				IL_01e3: ldloc.2
				IL_01e4: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetResult(!0)

				IL_01e9: ret
			} // end of method '<<<Main>$>b__15>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x37e0
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__15>d'::SetStateMachine

		} // end of class <<<Main>$>b__15>d

		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__17>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>t__builder'
			.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			.field public class Program/'<>c__DisplayClass0_0' '<>4__this'
			.field private class [System.Net.Http]System.Net.Http.HttpClient '<http>5__2'
			.field private class [System.Net.Http]System.Net.Http.HttpResponseMessage '<resp>5__3'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> '<>u__1'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> '<>u__2'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x37f0
				// Header size: 12
				// Code size: 716 (0x2cc)
				.maxstack 4
				.locals init (
					[0] int32,
					[1] class Program/'<>c__DisplayClass0_0',
					[2] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[3] string,
					[4] string,
					[5] class [System.Runtime]System.Uri,
					[6] string,
					[7] class [System.Net.Http]System.Net.Http.HttpClientHandler,
					[8] valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues,
					[9] class Capability,
					[10] string,
					[11] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[12] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[13] string,
					[14] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>,
					[15] valuetype [System.Runtime]System.Nullable`1<int32>,
					[16] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
				IL_0006: stloc.0
				IL_0007: ldarg.0
				IL_0008: ldfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>4__this'
				IL_000d: stloc.1
				.try
				{
					IL_000e: ldloc.0
					IL_000f: ldc.i4.1
					IL_0010: ble.un IL_014d

					IL_0015: ldarg.0
					IL_0016: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::ctx
					IL_001b: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_0020: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
					IL_0025: ldstr "target"
					IL_002a: callvirt instance valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::get_Item(string)
					IL_002f: stloc.s 8
					IL_0031: ldloca.s 8
					IL_0033: constrained. [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues
					IL_0039: callvirt instance string [System.Runtime]System.Object::ToString()
					IL_003e: stloc.3
					IL_003f: ldarg.0
					IL_0040: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::ctx
					IL_0045: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_004a: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
					IL_004f: ldstr "cap"
					IL_0054: callvirt instance valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::get_Item(string)
					IL_0059: stloc.s 8
					IL_005b: ldloca.s 8
					IL_005d: constrained. [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues
					IL_0063: callvirt instance string [System.Runtime]System.Object::ToString()
					IL_0068: stloc.s 4
					IL_006a: ldloc.3
					IL_006b: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
					IL_0070: brfalse.s IL_0082

					IL_0072: ldstr "missing target"
					IL_0077: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_007c: stloc.2
					IL_007d: leave IL_02b0

					IL_0082: ldloc.s 4
					IL_0084: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
					IL_0089: brfalse.s IL_009b

					IL_008b: ldstr "missing capability"
					IL_0090: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_0095: stloc.2
					IL_0096: leave IL_02b0

					IL_009b: ldloc.3
					IL_009c: ldc.i4.1
					IL_009d: ldloca.s 5
					IL_009f: call bool [System.Runtime]System.Uri::TryCreate(string, valuetype [System.Runtime]System.UriKind, class [System.Runtime]System.Uri&)
					IL_00a4: brtrue.s IL_00b6

					IL_00a6: ldstr "invalid target url"
					IL_00ab: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_00b0: stloc.2
					IL_00b1: leave IL_02b0

					IL_00b6: ldloc.s 5
					IL_00b8: callvirt instance string [System.Runtime]System.Uri::get_Scheme()
					IL_00bd: ldstr "http"
					IL_00c2: call bool [System.Runtime]System.String::op_Inequality(string, string)
					IL_00c7: brfalse.s IL_00ec

					IL_00c9: ldloc.s 5
					IL_00cb: callvirt instance string [System.Runtime]System.Uri::get_Scheme()
					IL_00d0: ldstr "https"
					IL_00d5: call bool [System.Runtime]System.String::op_Inequality(string, string)
					IL_00da: brfalse.s IL_00ec

					IL_00dc: ldstr "invalid scheme"
					IL_00e1: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_00e6: stloc.2
					IL_00e7: leave IL_02b0

					IL_00ec: ldloc.s 5
					IL_00ee: callvirt instance string [System.Runtime]System.Uri::get_Host()
					IL_00f3: call bool Program::'<<Main>$>g__IsLoopbackHost|0_16'(string)
					IL_00f8: brtrue.s IL_010a

					IL_00fa: ldstr "only loopback targets allowed"
					IL_00ff: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_0104: stloc.2
					IL_0105: leave IL_02b0

					IL_010a: ldloc.1
					IL_010b: ldloc.s 4
					IL_010d: ldloca.s 9
					IL_010f: ldloca.s 6
					IL_0111: call instance bool Program/'<>c__DisplayClass0_0'::'<<Main>$>g__TryReadCapability|13'(string, class Capability&, string&)
					IL_0116: brtrue.s IL_0125

					IL_0118: ldloc.s 6
					IL_011a: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
					IL_011f: stloc.2
					IL_0120: leave IL_02b0

					IL_0125: newobj instance void [System.Net.Http]System.Net.Http.HttpClientHandler::.ctor()
					IL_012a: dup
					IL_012b: ldc.i4.0
					IL_012c: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_AllowAutoRedirect(bool)
					IL_0131: stloc.s 7
					IL_0133: ldarg.0
					IL_0134: ldloc.s 7
					IL_0136: newobj instance void [System.Net.Http]System.Net.Http.HttpClient::.ctor(class [System.Net.Http]System.Net.Http.HttpMessageHandler)
					IL_013b: dup
					IL_013c: ldc.i4.5
					IL_013d: conv.i8
					IL_013e: call valuetype [System.Runtime]System.TimeSpan [System.Runtime]System.TimeSpan::FromSeconds(int64)
					IL_0143: callvirt instance void [System.Net.Http]System.Net.Http.HttpClient::set_Timeout(valuetype [System.Runtime]System.TimeSpan)
					IL_0148: stfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'

					IL_014d: nop
					.try
					{
						IL_014e: ldloc.0
						IL_014f: ldc.i4.1
						IL_0150: pop
						IL_0151: pop
						IL_0152: nop
						.try
						{
							IL_0153: ldloc.0
							IL_0154: brfalse.s IL_019b

							IL_0156: ldloc.0
							IL_0157: ldc.i4.1
							IL_0158: beq.s IL_01c9

							IL_015a: ldarg.0
							IL_015b: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'
							IL_0160: ldloc.s 5
							IL_0162: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::GetAsync(class [System.Runtime]System.Uri)
							IL_0167: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
							IL_016c: stloc.s 12
							IL_016e: ldloca.s 12
							IL_0170: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
							IL_0175: brtrue.s IL_01b8

							IL_0177: ldarg.0
							IL_0178: ldc.i4.0
							IL_0179: dup
							IL_017a: stloc.0
							IL_017b: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
							IL_0180: ldarg.0
							IL_0181: ldloc.s 12
							IL_0183: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__1'
							IL_0188: ldarg.0
							IL_0189: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
							IL_018e: ldloca.s 12
							IL_0190: ldarg.0
							IL_0191: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'>(!!0&, !!1&)
							IL_0196: leave IL_02cb

							IL_019b: ldarg.0
							IL_019c: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__1'
							IL_01a1: stloc.s 12
							IL_01a3: ldarg.0
							IL_01a4: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__1'
							IL_01a9: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
							IL_01af: ldarg.0
							IL_01b0: ldc.i4.m1
							IL_01b1: dup
							IL_01b2: stloc.0
							IL_01b3: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'

							IL_01b8: ldloca.s 12
							IL_01ba: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
							IL_01bf: stloc.s 11
							IL_01c1: ldarg.0
							IL_01c2: ldloc.s 11
							IL_01c4: stfld class [System.Net.Http]System.Net.Http.HttpResponseMessage Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<resp>5__3'

							IL_01c9: nop
							.try
							{
								IL_01ca: ldloc.0
								IL_01cb: ldc.i4.1
								IL_01cc: beq.s IL_0212

								IL_01ce: ldarg.0
								IL_01cf: ldfld class [System.Net.Http]System.Net.Http.HttpResponseMessage Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<resp>5__3'
								IL_01d4: callvirt instance class [System.Net.Http]System.Net.Http.HttpContent [System.Net.Http]System.Net.Http.HttpResponseMessage::get_Content()
								IL_01d9: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<string> [System.Net.Http]System.Net.Http.HttpContent::ReadAsStringAsync()
								IL_01de: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<string>::GetAwaiter()
								IL_01e3: stloc.s 14
								IL_01e5: ldloca.s 14
								IL_01e7: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::get_IsCompleted()
								IL_01ec: brtrue.s IL_022f

								IL_01ee: ldarg.0
								IL_01ef: ldc.i4.1
								IL_01f0: dup
								IL_01f1: stloc.0
								IL_01f2: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
								IL_01f7: ldarg.0
								IL_01f8: ldloc.s 14
								IL_01fa: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__2'
								IL_01ff: ldarg.0
								IL_0200: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
								IL_0205: ldloca.s 14
								IL_0207: ldarg.0
								IL_0208: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'>(!!0&, !!1&)
								IL_020d: leave IL_02cb

								IL_0212: ldarg.0
								IL_0213: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__2'
								IL_0218: stloc.s 14
								IL_021a: ldarg.0
								IL_021b: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>u__2'
								IL_0220: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>
								IL_0226: ldarg.0
								IL_0227: ldc.i4.m1
								IL_0228: dup
								IL_0229: stloc.0
								IL_022a: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'

								IL_022f: ldloca.s 14
								IL_0231: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::GetResult()
								IL_0236: stloc.s 13
								IL_0238: ldloc.s 13
								IL_023a: stloc.s 10
								IL_023c: ldloc.s 10
								IL_023e: ldnull
								IL_023f: ldnull
								IL_0240: ldloca.s 15
								IL_0242: initobj valuetype [System.Runtime]System.Nullable`1<int32>
								IL_0248: ldloc.s 15
								IL_024a: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
								IL_024f: stloc.2
								IL_0250: leave.s IL_02b0
							} // end .try
							finally
							{
								IL_0252: ldloc.0
								IL_0253: ldc.i4.0
								IL_0254: bge.s IL_0269

								IL_0256: ldarg.0
								IL_0257: ldfld class [System.Net.Http]System.Net.Http.HttpResponseMessage Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<resp>5__3'
								IL_025c: brfalse.s IL_0269

								IL_025e: ldarg.0
								IL_025f: ldfld class [System.Net.Http]System.Net.Http.HttpResponseMessage Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<resp>5__3'
								IL_0264: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

								IL_0269: endfinally
							} // end handler
						} // end .try
						catch [System.Runtime]System.Object
						{
							IL_026a: pop
							IL_026b: ldstr "fetch failed"
							IL_0270: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::BadRequest<string>(!!0)
							IL_0275: stloc.2
							IL_0276: leave.s IL_02b0
						} // end handler
					} // end .try
					finally
					{
						IL_0278: ldloc.0
						IL_0279: ldc.i4.0
						IL_027a: bge.s IL_028f

						IL_027c: ldarg.0
						IL_027d: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'
						IL_0282: brfalse.s IL_028f

						IL_0284: ldarg.0
						IL_0285: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'
						IL_028a: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

						IL_028f: endfinally
					} // end handler
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_0290: stloc.s 16
					IL_0292: ldarg.0
					IL_0293: ldc.i4.s -2
					IL_0295: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
					IL_029a: ldarg.0
					IL_029b: ldnull
					IL_029c: stfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'
					IL_02a1: ldarg.0
					IL_02a2: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
					IL_02a7: ldloc.s 16
					IL_02a9: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetException(class [System.Runtime]System.Exception)
					IL_02ae: leave.s IL_02cb
				} // end handler

				IL_02b0: ldarg.0
				IL_02b1: ldc.i4.s -2
				IL_02b3: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
				IL_02b8: ldarg.0
				IL_02b9: ldnull
				IL_02ba: stfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<http>5__2'
				IL_02bf: ldarg.0
				IL_02c0: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
				IL_02c5: ldloc.2
				IL_02c6: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetResult(!0)

				IL_02cb: ret
			} // end of method '<<<Main>$>b__17>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x3b2c
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__17>d'::SetStateMachine

		} // end of class <<<Main>$>b__17>d

		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__18>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder '<>t__builder'
			.field public class Program/'<>c__DisplayClass0_0' '<>4__this'
			.field private class Program/'<>c__DisplayClass0_1' '<>8__1'
			.field private class [System.Net.Http]System.Net.Http.HttpClientHandler '<handler>5__2'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter '<>u__1'
			.field private string '<url>5__3'
			.field private class [System.Text.Json]System.Text.Json.JsonDocument '<doc>5__4'
			.field private string '<current>5__5'
			.field private string '<origin>5__6'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> '<>u__2'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> '<>u__3'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)
			.field private int32 '<hop>5__7'
			.field private class [System.Runtime]System.Uri '<curUri>5__8'
			.field private class [System.Net.Http]System.Net.Http.HttpClientHandler '<crossHandler>5__9'
			.field private class [System.Net.Http]System.Net.Http.HttpClient '<crossHttp>5__10'

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x3b3c
				// Header size: 12
				// Code size: 1849 (0x739)
				.maxstack 4
				.locals init (
					[0] int32,
					[1] class Program/'<>c__DisplayClass0_0',
					[2] class [System.Net.Primitives]System.Net.CookieContainer,
					[3] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter,
					[4] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[5] string,
					[6] string,
					[7] char,
					[8] string,
					[9] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter,
					[10] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter,
					[11] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[12] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[13] string,
					[14] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>,
					[15] valuetype [System.Text.Json]System.Text.Json.JsonDocumentOptions,
					[16] valuetype [System.Text.Json]System.Text.Json.JsonElement,
					[17] valuetype [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler,
					[18] class [System.Net.Http]System.Net.Http.HttpRequestMessage,
					[19] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[20] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[21] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[22] int32,
					[23] string,
					[24] string,
					[25] class [System.Runtime]System.Uri,
					[26] class [System.Runtime]System.Uri,
					[27] class [System.Runtime]System.Uri,
					[28] class [System.Net.Http]System.Net.Http.HttpRequestMessage,
					[29] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[30] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
				IL_0006: stloc.0
				IL_0007: ldarg.0
				IL_0008: ldfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>4__this'
				IL_000d: stloc.1
				.try
				{
					IL_000e: ldloc.0
					IL_000f: brfalse.s IL_006d

					IL_0011: ldloc.0
					IL_0012: ldc.i4.1
					IL_0013: sub
					IL_0014: ldc.i4.5
					IL_0015: ble.un IL_00b6

					IL_001a: ldarg.0
					IL_001b: newobj instance void Program/'<>c__DisplayClass0_1'::.ctor()
					IL_0020: stfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
					IL_0025: ldarg.0
					IL_0026: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
					IL_002b: ldloc.1
					IL_002c: stfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_1'::'CS$<>8__locals1'
					IL_0031: ldc.i4 2000
					IL_0036: call class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Threading.Tasks.Task::Delay(int32)
					IL_003b: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter [System.Runtime]System.Threading.Tasks.Task::GetAwaiter()
					IL_0040: stloc.3
					IL_0041: ldloca.s 3
					IL_0043: call instance bool [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::get_IsCompleted()
					IL_0048: brtrue.s IL_0089

					IL_004a: ldarg.0
					IL_004b: ldc.i4.0
					IL_004c: dup
					IL_004d: stloc.0
					IL_004e: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
					IL_0053: ldarg.0
					IL_0054: ldloc.3
					IL_0055: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
					IL_005a: ldarg.0
					IL_005b: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
					IL_0060: ldloca.s 3
					IL_0062: ldarg.0
					IL_0063: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
					IL_0068: leave IL_0738

					IL_006d: ldarg.0
					IL_006e: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
					IL_0073: stloc.3
					IL_0074: ldarg.0
					IL_0075: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
					IL_007a: initobj [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter
					IL_0080: ldarg.0
					IL_0081: ldc.i4.m1
					IL_0082: dup
					IL_0083: stloc.0
					IL_0084: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

					IL_0089: ldloca.s 3
					IL_008b: call instance void [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::GetResult()
					IL_0090: newobj instance void [System.Net.Primitives]System.Net.CookieContainer::.ctor()
					IL_0095: stloc.2
					IL_0096: ldarg.0
					IL_0097: newobj instance void [System.Net.Http]System.Net.Http.HttpClientHandler::.ctor()
					IL_009c: dup
					IL_009d: ldloc.2
					IL_009e: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_CookieContainer(class [System.Net.Primitives]System.Net.CookieContainer)
					IL_00a3: dup
					IL_00a4: ldc.i4.0
					IL_00a5: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_AllowAutoRedirect(bool)
					IL_00aa: dup
					IL_00ab: ldc.i4.1
					IL_00ac: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_UseCookies(bool)
					IL_00b1: stfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<handler>5__2'

					IL_00b6: nop
					.try
					{
						IL_00b7: ldloc.0
						IL_00b8: ldc.i4.1
						IL_00b9: sub
						IL_00ba: ldc.i4.5
						IL_00bb: ble.un.s IL_00e0

						IL_00bd: ldarg.0
						IL_00be: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
						IL_00c3: ldarg.0
						IL_00c4: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<handler>5__2'
						IL_00c9: newobj instance void [System.Net.Http]System.Net.Http.HttpClient::.ctor(class [System.Net.Http]System.Net.Http.HttpMessageHandler)
						IL_00ce: dup
						IL_00cf: ldc.i4.8
						IL_00d0: conv.i8
						IL_00d1: call valuetype [System.Runtime]System.TimeSpan [System.Runtime]System.TimeSpan::FromSeconds(int64)
						IL_00d6: callvirt instance void [System.Net.Http]System.Net.Http.HttpClient::set_Timeout(valuetype [System.Runtime]System.TimeSpan)
						IL_00db: stfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http

						IL_00e0: nop
						.try
						{
							IL_00e1: ldloc.0
							IL_00e2: ldc.i4.1
							IL_00e3: sub
							IL_00e4: ldc.i4.5
							IL_00e5: pop
							IL_00e6: pop
							// loop start (head: IL_00e7)
								IL_00e7: nop
								.try
								{
									IL_00e8: ldloc.0
									IL_00e9: ldc.i4.1
									IL_00ea: sub
									IL_00eb: switch (IL_0159, IL_01c1, IL_022e, IL_02a6, IL_02e7, IL_02e7)

									IL_0108: ldloc.1
									IL_0109: ldfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string> Program/'<>c__DisplayClass0_0'::submitQueue
									IL_010e: ldarg.0
									IL_010f: ldflda string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<url>5__3'
									IL_0114: callvirt instance bool class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string>::TryDequeue(!0&)
									IL_0119: brtrue.s IL_0182

									IL_011b: ldc.i4 500
									IL_0120: call class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Threading.Tasks.Task::Delay(int32)
									IL_0125: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter [System.Runtime]System.Threading.Tasks.Task::GetAwaiter()
									IL_012a: stloc.s 9
									IL_012c: ldloca.s 9
									IL_012e: call instance bool [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::get_IsCompleted()
									IL_0133: brtrue.s IL_0176

									IL_0135: ldarg.0
									IL_0136: ldc.i4.1
									IL_0137: dup
									IL_0138: stloc.0
									IL_0139: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
									IL_013e: ldarg.0
									IL_013f: ldloc.s 9
									IL_0141: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_0146: ldarg.0
									IL_0147: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
									IL_014c: ldloca.s 9
									IL_014e: ldarg.0
									IL_014f: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
									IL_0154: leave IL_0738

									IL_0159: ldarg.0
									IL_015a: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_015f: stloc.s 9
									IL_0161: ldarg.0
									IL_0162: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_0167: initobj [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter
									IL_016d: ldarg.0
									IL_016e: ldc.i4.m1
									IL_016f: dup
									IL_0170: stloc.0
									IL_0171: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

									IL_0176: ldloca.s 9
									IL_0178: call instance void [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::GetResult()
									IL_017d: leave IL_00e7

									IL_0182: ldarg.0
									IL_0183: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
									IL_0188: callvirt instance class [System.Runtime]System.Threading.Tasks.Task Program/'<>c__DisplayClass0_1'::'<<Main>$>g__EnsureLoggedIn|20'()
									IL_018d: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter [System.Runtime]System.Threading.Tasks.Task::GetAwaiter()
									IL_0192: stloc.s 10
									IL_0194: ldloca.s 10
									IL_0196: call instance bool [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::get_IsCompleted()
									IL_019b: brtrue.s IL_01de

									IL_019d: ldarg.0
									IL_019e: ldc.i4.2
									IL_019f: dup
									IL_01a0: stloc.0
									IL_01a1: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
									IL_01a6: ldarg.0
									IL_01a7: ldloc.s 10
									IL_01a9: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_01ae: ldarg.0
									IL_01af: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
									IL_01b4: ldloca.s 10
									IL_01b6: ldarg.0
									IL_01b7: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
									IL_01bc: leave IL_0738

									IL_01c1: ldarg.0
									IL_01c2: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_01c7: stloc.s 10
									IL_01c9: ldarg.0
									IL_01ca: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__1'
									IL_01cf: initobj [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter
									IL_01d5: ldarg.0
									IL_01d6: ldc.i4.m1
									IL_01d7: dup
									IL_01d8: stloc.0
									IL_01d9: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

									IL_01de: ldloca.s 10
									IL_01e0: call instance void [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter::GetResult()
									IL_01e5: ldarg.0
									IL_01e6: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
									IL_01eb: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
									IL_01f0: ldstr "http://127.0.0.1:5000/admin/hint-token"
									IL_01f5: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::GetAsync(string)
									IL_01fa: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
									IL_01ff: stloc.s 12
									IL_0201: ldloca.s 12
									IL_0203: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
									IL_0208: brtrue.s IL_024b

									IL_020a: ldarg.0
									IL_020b: ldc.i4.3
									IL_020c: dup
									IL_020d: stloc.0
									IL_020e: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
									IL_0213: ldarg.0
									IL_0214: ldloc.s 12
									IL_0216: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
									IL_021b: ldarg.0
									IL_021c: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
									IL_0221: ldloca.s 12
									IL_0223: ldarg.0
									IL_0224: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
									IL_0229: leave IL_0738

									IL_022e: ldarg.0
									IL_022f: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
									IL_0234: stloc.s 12
									IL_0236: ldarg.0
									IL_0237: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
									IL_023c: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
									IL_0242: ldarg.0
									IL_0243: ldc.i4.m1
									IL_0244: dup
									IL_0245: stloc.0
									IL_0246: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

									IL_024b: ldloca.s 12
									IL_024d: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
									IL_0252: stloc.s 11
									IL_0254: ldloc.s 11
									IL_0256: stloc.s 4
									IL_0258: ldloc.s 4
									IL_025a: callvirt instance bool [System.Net.Http]System.Net.Http.HttpResponseMessage::get_IsSuccessStatusCode()
									IL_025f: brtrue.s IL_0266

									IL_0261: leave IL_00e7

									IL_0266: ldloc.s 4
									IL_0268: callvirt instance class [System.Net.Http]System.Net.Http.HttpContent [System.Net.Http]System.Net.Http.HttpResponseMessage::get_Content()
									IL_026d: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<string> [System.Net.Http]System.Net.Http.HttpContent::ReadAsStringAsync()
									IL_0272: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<string>::GetAwaiter()
									IL_0277: stloc.s 14
									IL_0279: ldloca.s 14
									IL_027b: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::get_IsCompleted()
									IL_0280: brtrue.s IL_02c3

									IL_0282: ldarg.0
									IL_0283: ldc.i4.4
									IL_0284: dup
									IL_0285: stloc.0
									IL_0286: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
									IL_028b: ldarg.0
									IL_028c: ldloc.s 14
									IL_028e: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__3'
									IL_0293: ldarg.0
									IL_0294: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
									IL_0299: ldloca.s 14
									IL_029b: ldarg.0
									IL_029c: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
									IL_02a1: leave IL_0738

									IL_02a6: ldarg.0
									IL_02a7: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__3'
									IL_02ac: stloc.s 14
									IL_02ae: ldarg.0
									IL_02af: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__3'
									IL_02b4: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>
									IL_02ba: ldarg.0
									IL_02bb: ldc.i4.m1
									IL_02bc: dup
									IL_02bd: stloc.0
									IL_02be: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

									IL_02c3: ldloca.s 14
									IL_02c5: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::GetResult()
									IL_02ca: stloc.s 13
									IL_02cc: ldloc.s 13
									IL_02ce: stloc.s 5
									IL_02d0: ldarg.0
									IL_02d1: ldloc.s 5
									IL_02d3: ldloca.s 15
									IL_02d5: initobj [System.Text.Json]System.Text.Json.JsonDocumentOptions
									IL_02db: ldloc.s 15
									IL_02dd: call class [System.Text.Json]System.Text.Json.JsonDocument [System.Text.Json]System.Text.Json.JsonDocument::Parse(string, valuetype [System.Text.Json]System.Text.Json.JsonDocumentOptions)
									IL_02e2: stfld class [System.Text.Json]System.Text.Json.JsonDocument Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<doc>5__4'

									IL_02e7: nop
									.try
									{
										IL_02e8: ldloc.0
										IL_02e9: ldc.i4.5
										IL_02ea: beq IL_03ff

										IL_02ef: ldloc.0
										IL_02f0: ldc.i4.6
										IL_02f1: beq IL_0576

										IL_02f6: ldarg.0
										IL_02f7: ldfld class [System.Text.Json]System.Text.Json.JsonDocument Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<doc>5__4'
										IL_02fc: callvirt instance valuetype [System.Text.Json]System.Text.Json.JsonElement [System.Text.Json]System.Text.Json.JsonDocument::get_RootElement()
										IL_0301: stloc.s 16
										IL_0303: ldloca.s 16
										IL_0305: ldstr "capability"
										IL_030a: call instance valuetype [System.Text.Json]System.Text.Json.JsonElement [System.Text.Json]System.Text.Json.JsonElement::GetProperty(string)
										IL_030f: stloc.s 16
										IL_0311: ldloca.s 16
										IL_0313: call instance string [System.Text.Json]System.Text.Json.JsonElement::GetString()
										IL_0318: dup
										IL_0319: brtrue.s IL_0321

										IL_031b: pop
										IL_031c: ldstr ""

										IL_0321: stloc.s 6
										IL_0323: ldarg.0
										IL_0324: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<url>5__3'
										IL_0329: ldc.i4.s 63
										IL_032b: callvirt instance bool [System.Runtime]System.String::Contains(char)
										IL_0330: brtrue.s IL_0336

										IL_0332: ldc.i4.s 63
										IL_0334: br.s IL_0338

										IL_0336: ldc.i4.s 38

										IL_0338: stloc.s 7
										IL_033a: ldarg.0
										IL_033b: ldc.i4.s 25
										IL_033d: ldc.i4.3
										IL_033e: newobj instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::.ctor(int32, int32)
										IL_0343: stloc.s 17
										IL_0345: ldloca.s 17
										IL_0347: ldstr "http://127.0.0.1:5000"
										IL_034c: call instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::AppendLiteral(string)
										IL_0351: ldloca.s 17
										IL_0353: ldarg.0
										IL_0354: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<url>5__3'
										IL_0359: call instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::AppendFormatted(string)
										IL_035e: ldloca.s 17
										IL_0360: ldloc.s 7
										IL_0362: call instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::AppendFormatted<char>(!!0)
										IL_0367: ldloca.s 17
										IL_0369: ldstr "cap="
										IL_036e: call instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::AppendLiteral(string)
										IL_0373: ldloca.s 17
										IL_0375: ldloc.s 6
										IL_0377: call string [System.Runtime]System.Uri::EscapeDataString(string)
										IL_037c: call instance void [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::AppendFormatted(string)
										IL_0381: ldloca.s 17
										IL_0383: call instance string [System.Runtime]System.Runtime.CompilerServices.DefaultInterpolatedStringHandler::ToStringAndClear()
										IL_0388: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
										IL_038d: ldarg.0
										IL_038e: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
										IL_0393: stloc.s 8
										IL_0395: ldarg.0
										IL_0396: ldstr "127.0.0.1:5000"
										IL_039b: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<origin>5__6'
										IL_03a0: ldarg.0
										IL_03a1: ldc.i4.0
										IL_03a2: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<hop>5__7'
										IL_03a7: br IL_068a

										IL_03ac: ldarg.0
										IL_03ad: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
										IL_03b2: ldc.i4.1
										IL_03b3: ldarg.0
										IL_03b4: ldflda class [System.Runtime]System.Uri Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<curUri>5__8'
										IL_03b9: call bool [System.Runtime]System.Uri::TryCreate(string, valuetype [System.Runtime]System.UriKind, class [System.Runtime]System.Uri&)
										IL_03be: brfalse IL_0696

										IL_03c3: call class [System.Net.Http]System.Net.Http.HttpMethod [System.Net.Http]System.Net.Http.HttpMethod::get_Get()
										IL_03c8: ldarg.0
										IL_03c9: ldfld class [System.Runtime]System.Uri Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<curUri>5__8'
										IL_03ce: newobj instance void [System.Net.Http]System.Net.Http.HttpRequestMessage::.ctor(class [System.Net.Http]System.Net.Http.HttpMethod, class [System.Runtime]System.Uri)
										IL_03d3: stloc.s 18
										IL_03d5: ldloc.s 18
										IL_03d7: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders [System.Net.Http]System.Net.Http.HttpRequestMessage::get_Headers()
										IL_03dc: ldstr "Referer"
										IL_03e1: ldloc.s 8
										IL_03e3: callvirt instance bool [System.Net.Http]System.Net.Http.Headers.HttpHeaders::TryAddWithoutValidation(string, string)
										IL_03e8: pop
										IL_03e9: ldloc.s 18
										IL_03eb: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders [System.Net.Http]System.Net.Http.HttpRequestMessage::get_Headers()
										IL_03f0: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpHeaderValueCollection`1<class [System.Net.Http]System.Net.Http.Headers.ProductInfoHeaderValue> [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders::get_UserAgent()
										IL_03f5: ldstr "AdminBot/1.0"
										IL_03fa: callvirt instance void class [System.Net.Http]System.Net.Http.Headers.HttpHeaderValueCollection`1<class [System.Net.Http]System.Net.Http.Headers.ProductInfoHeaderValue>::ParseAdd(string)

										IL_03ff: nop
										.try
										{
											IL_0400: ldloc.0
											IL_0401: ldc.i4.5
											IL_0402: beq.s IL_044a

											IL_0404: ldarg.0
											IL_0405: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
											IL_040a: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
											IL_040f: ldloc.s 18
											IL_0411: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::SendAsync(class [System.Net.Http]System.Net.Http.HttpRequestMessage)
											IL_0416: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
											IL_041b: stloc.s 21
											IL_041d: ldloca.s 21
											IL_041f: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
											IL_0424: brtrue.s IL_0467

											IL_0426: ldarg.0
											IL_0427: ldc.i4.5
											IL_0428: dup
											IL_0429: stloc.0
											IL_042a: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
											IL_042f: ldarg.0
											IL_0430: ldloc.s 21
											IL_0432: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
											IL_0437: ldarg.0
											IL_0438: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
											IL_043d: ldloca.s 21
											IL_043f: ldarg.0
											IL_0440: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
											IL_0445: leave IL_0738

											IL_044a: ldarg.0
											IL_044b: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
											IL_0450: stloc.s 21
											IL_0452: ldarg.0
											IL_0453: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
											IL_0458: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
											IL_045e: ldarg.0
											IL_045f: ldc.i4.m1
											IL_0460: dup
											IL_0461: stloc.0
											IL_0462: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

											IL_0467: ldloca.s 21
											IL_0469: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
											IL_046e: stloc.s 20
											IL_0470: ldloc.s 20
											IL_0472: stloc.s 19
											IL_0474: leave.s IL_047c
										} // end .try
										catch [System.Runtime]System.Object
										{
											IL_0476: pop
											IL_0477: leave IL_0696
										} // end handler

										IL_047c: ldloc.s 19
										IL_047e: callvirt instance valuetype [System.Net.Primitives]System.Net.HttpStatusCode [System.Net.Http]System.Net.Http.HttpResponseMessage::get_StatusCode()
										IL_0483: stloc.s 22
										IL_0485: ldloc.s 22
										IL_0487: ldc.i4 300
										IL_048c: blt IL_0696

										IL_0491: ldloc.s 22
										IL_0493: ldc.i4 400
										IL_0498: bge IL_0696

										IL_049d: ldloc.s 19
										IL_049f: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpResponseHeaders [System.Net.Http]System.Net.Http.HttpResponseMessage::get_Headers()
										IL_04a4: callvirt instance class [System.Runtime]System.Uri [System.Net.Http]System.Net.Http.Headers.HttpResponseHeaders::get_Location()
										IL_04a9: brfalse IL_0696

										IL_04ae: ldloc.s 19
										IL_04b0: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpResponseHeaders [System.Net.Http]System.Net.Http.HttpResponseMessage::get_Headers()
										IL_04b5: callvirt instance class [System.Runtime]System.Uri [System.Net.Http]System.Net.Http.Headers.HttpResponseHeaders::get_Location()
										IL_04ba: callvirt instance string [System.Runtime]System.Uri::get_OriginalString()
										IL_04bf: stloc.s 23
										IL_04c1: ldloc.s 23
										IL_04c3: ldstr "(?i)%0[9ad]|[\\t\\r\\n]"
										IL_04c8: ldstr ""
										IL_04cd: call string [System.Text.RegularExpressions]System.Text.RegularExpressions.Regex::Replace(string, string, string)
										IL_04d2: stloc.s 24
										IL_04d4: ldloc.s 24
										IL_04d6: ldstr "//"
										IL_04db: ldc.i4.4
										IL_04dc: callvirt instance bool [System.Runtime]System.String::StartsWith(string, valuetype [System.Runtime]System.StringComparison)
										IL_04e1: brfalse.s IL_04fc

										IL_04e3: ldarg.0
										IL_04e4: ldfld class [System.Runtime]System.Uri Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<curUri>5__8'
										IL_04e9: callvirt instance string [System.Runtime]System.Uri::get_Scheme()
										IL_04ee: ldstr ":"
										IL_04f3: ldloc.s 24
										IL_04f5: call string [System.Runtime]System.String::Concat(string, string, string)
										IL_04fa: stloc.s 24

										IL_04fc: ldloc.s 24
										IL_04fe: ldc.i4.1
										IL_04ff: ldloca.s 26
										IL_0501: call bool [System.Runtime]System.Uri::TryCreate(string, valuetype [System.Runtime]System.UriKind, class [System.Runtime]System.Uri&)
										IL_0506: brfalse.s IL_050e

										IL_0508: ldloc.s 26
										IL_050a: stloc.s 25
										IL_050c: br.s IL_0526

										IL_050e: ldarg.0
										IL_050f: ldfld class [System.Runtime]System.Uri Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<curUri>5__8'
										IL_0514: ldloc.s 24
										IL_0516: ldloca.s 27
										IL_0518: call bool [System.Runtime]System.Uri::TryCreate(class [System.Runtime]System.Uri, string, class [System.Runtime]System.Uri&)
										IL_051d: brfalse IL_0696

										IL_0522: ldloc.s 27
										IL_0524: stloc.s 25

										IL_0526: ldarg.0
										IL_0527: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
										IL_052c: stloc.s 8
										IL_052e: ldarg.0
										IL_052f: ldloc.s 25
										IL_0531: callvirt instance string [System.Runtime]System.Object::ToString()
										IL_0536: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
										IL_053b: ldloc.s 25
										IL_053d: callvirt instance string [System.Runtime]System.Uri::get_Authority()
										IL_0542: ldarg.0
										IL_0543: ldfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<origin>5__6'
										IL_0548: call bool [System.Runtime]System.String::op_Inequality(string, string)
										IL_054d: brfalse IL_0678

										IL_0552: ldarg.0
										IL_0553: newobj instance void [System.Net.Http]System.Net.Http.HttpClientHandler::.ctor()
										IL_0558: dup
										IL_0559: newobj instance void [System.Net.Primitives]System.Net.CookieContainer::.ctor()
										IL_055e: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_CookieContainer(class [System.Net.Primitives]System.Net.CookieContainer)
										IL_0563: dup
										IL_0564: ldc.i4.0
										IL_0565: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_AllowAutoRedirect(bool)
										IL_056a: dup
										IL_056b: ldc.i4.1
										IL_056c: callvirt instance void [System.Net.Http]System.Net.Http.HttpClientHandler::set_UseCookies(bool)
										IL_0571: stfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHandler>5__9'

										IL_0576: nop
										.try
										{
											IL_0577: ldloc.0
											IL_0578: ldc.i4.6
											IL_0579: beq.s IL_0599

											IL_057b: ldarg.0
											IL_057c: ldarg.0
											IL_057d: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHandler>5__9'
											IL_0582: newobj instance void [System.Net.Http]System.Net.Http.HttpClient::.ctor(class [System.Net.Http]System.Net.Http.HttpMessageHandler)
											IL_0587: dup
											IL_0588: ldc.i4.5
											IL_0589: conv.i8
											IL_058a: call valuetype [System.Runtime]System.TimeSpan [System.Runtime]System.TimeSpan::FromSeconds(int64)
											IL_058f: callvirt instance void [System.Net.Http]System.Net.Http.HttpClient::set_Timeout(valuetype [System.Runtime]System.TimeSpan)
											IL_0594: stfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHttp>5__10'

											IL_0599: nop
											.try
											{
												IL_059a: ldloc.0
												IL_059b: ldc.i4.6
												IL_059c: beq.s IL_05d6

												IL_059e: call class [System.Net.Http]System.Net.Http.HttpMethod [System.Net.Http]System.Net.Http.HttpMethod::get_Get()
												IL_05a3: ldloc.s 25
												IL_05a5: newobj instance void [System.Net.Http]System.Net.Http.HttpRequestMessage::.ctor(class [System.Net.Http]System.Net.Http.HttpMethod, class [System.Runtime]System.Uri)
												IL_05aa: stloc.s 28
												IL_05ac: ldloc.s 28
												IL_05ae: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders [System.Net.Http]System.Net.Http.HttpRequestMessage::get_Headers()
												IL_05b3: ldstr "Referer"
												IL_05b8: ldloc.s 8
												IL_05ba: callvirt instance bool [System.Net.Http]System.Net.Http.Headers.HttpHeaders::TryAddWithoutValidation(string, string)
												IL_05bf: pop
												IL_05c0: ldloc.s 28
												IL_05c2: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders [System.Net.Http]System.Net.Http.HttpRequestMessage::get_Headers()
												IL_05c7: callvirt instance class [System.Net.Http]System.Net.Http.Headers.HttpHeaderValueCollection`1<class [System.Net.Http]System.Net.Http.Headers.ProductInfoHeaderValue> [System.Net.Http]System.Net.Http.Headers.HttpRequestHeaders::get_UserAgent()
												IL_05cc: ldstr "AdminBot/1.0"
												IL_05d1: callvirt instance void class [System.Net.Http]System.Net.Http.Headers.HttpHeaderValueCollection`1<class [System.Net.Http]System.Net.Http.Headers.ProductInfoHeaderValue>::ParseAdd(string)

												IL_05d6: nop
												.try
												{
													IL_05d7: ldloc.0
													IL_05d8: ldc.i4.6
													IL_05d9: beq.s IL_061c

													IL_05db: ldarg.0
													IL_05dc: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHttp>5__10'
													IL_05e1: ldloc.s 28
													IL_05e3: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::SendAsync(class [System.Net.Http]System.Net.Http.HttpRequestMessage)
													IL_05e8: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
													IL_05ed: stloc.s 29
													IL_05ef: ldloca.s 29
													IL_05f1: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
													IL_05f6: brtrue.s IL_0639

													IL_05f8: ldarg.0
													IL_05f9: ldc.i4.6
													IL_05fa: dup
													IL_05fb: stloc.0
													IL_05fc: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
													IL_0601: ldarg.0
													IL_0602: ldloc.s 29
													IL_0604: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
													IL_0609: ldarg.0
													IL_060a: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
													IL_060f: ldloca.s 29
													IL_0611: ldarg.0
													IL_0612: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&, !!1&)
													IL_0617: leave IL_0738

													IL_061c: ldarg.0
													IL_061d: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
													IL_0622: stloc.s 29
													IL_0624: ldarg.0
													IL_0625: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>u__2'
													IL_062a: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
													IL_0630: ldarg.0
													IL_0631: ldc.i4.m1
													IL_0632: dup
													IL_0633: stloc.0
													IL_0634: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'

													IL_0639: ldloca.s 29
													IL_063b: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
													IL_0640: pop
													IL_0641: leave.s IL_0646
												} // end .try
												catch [System.Runtime]System.Object
												{
													IL_0643: pop
													IL_0644: leave.s IL_0646
												} // end handler

												IL_0646: leave.s IL_0696
											} // end .try
											finally
											{
												IL_0648: ldloc.0
												IL_0649: ldc.i4.0
												IL_064a: bge.s IL_065f

												IL_064c: ldarg.0
												IL_064d: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHttp>5__10'
												IL_0652: brfalse.s IL_065f

												IL_0654: ldarg.0
												IL_0655: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHttp>5__10'
												IL_065a: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

												IL_065f: endfinally
											} // end handler
										} // end .try
										finally
										{
											IL_0660: ldloc.0
											IL_0661: ldc.i4.0
											IL_0662: bge.s IL_0677

											IL_0664: ldarg.0
											IL_0665: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHandler>5__9'
											IL_066a: brfalse.s IL_0677

											IL_066c: ldarg.0
											IL_066d: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<crossHandler>5__9'
											IL_0672: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

											IL_0677: endfinally
										} // end handler

										IL_0678: ldarg.0
										IL_0679: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<hop>5__7'
										IL_067e: stloc.s 22
										IL_0680: ldarg.0
										IL_0681: ldloc.s 22
										IL_0683: ldc.i4.1
										IL_0684: add
										IL_0685: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<hop>5__7'

										IL_068a: ldarg.0
										IL_068b: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<hop>5__7'
										IL_0690: ldc.i4.5
										IL_0691: blt IL_03ac

										IL_0696: leave.s IL_06b0
									} // end .try
									finally
									{
										IL_0698: ldloc.0
										IL_0699: ldc.i4.0
										IL_069a: bge.s IL_06af

										IL_069c: ldarg.0
										IL_069d: ldfld class [System.Text.Json]System.Text.Json.JsonDocument Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<doc>5__4'
										IL_06a2: brfalse.s IL_06af

										IL_06a4: ldarg.0
										IL_06a5: ldfld class [System.Text.Json]System.Text.Json.JsonDocument Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<doc>5__4'
										IL_06aa: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

										IL_06af: endfinally
									} // end handler

									IL_06b0: ldarg.0
									IL_06b1: ldnull
									IL_06b2: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<url>5__3'
									IL_06b7: ldarg.0
									IL_06b8: ldnull
									IL_06b9: stfld class [System.Text.Json]System.Text.Json.JsonDocument Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<doc>5__4'
									IL_06be: ldarg.0
									IL_06bf: ldnull
									IL_06c0: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<current>5__5'
									IL_06c5: ldarg.0
									IL_06c6: ldnull
									IL_06c7: stfld string Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<origin>5__6'
									IL_06cc: leave IL_00e7
								} // end .try
								catch [System.Runtime]System.Object
								{
									IL_06d1: pop
									IL_06d2: leave IL_00e7
								} // end handler
							// end loop
						} // end .try
						finally
						{
							IL_06d7: ldloc.0
							IL_06d8: ldc.i4.0
							IL_06d9: bge.s IL_06f8

							IL_06db: ldarg.0
							IL_06dc: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
							IL_06e1: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
							IL_06e6: brfalse.s IL_06f8

							IL_06e8: ldarg.0
							IL_06e9: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
							IL_06ee: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
							IL_06f3: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

							IL_06f8: endfinally
						} // end handler
					} // end .try
					finally
					{
						IL_06f9: ldloc.0
						IL_06fa: ldc.i4.0
						IL_06fb: bge.s IL_0710

						IL_06fd: ldarg.0
						IL_06fe: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<handler>5__2'
						IL_0703: brfalse.s IL_0710

						IL_0705: ldarg.0
						IL_0706: ldfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<handler>5__2'
						IL_070b: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

						IL_0710: endfinally
					} // end handler
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_0711: stloc.s 30
					IL_0713: ldarg.0
					IL_0714: ldc.i4.s -2
					IL_0716: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
					IL_071b: ldarg.0
					IL_071c: ldnull
					IL_071d: stfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>8__1'
					IL_0722: ldarg.0
					IL_0723: ldnull
					IL_0724: stfld class [System.Net.Http]System.Net.Http.HttpClientHandler Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<handler>5__2'
					IL_0729: ldarg.0
					IL_072a: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
					IL_072f: ldloc.s 30
					IL_0731: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetException(class [System.Runtime]System.Exception)
					IL_0736: leave.s IL_0738
				} // end handler

				IL_0738: ret
			} // end of method '<<<Main>$>b__18>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x4360
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__18>d'::SetStateMachine

		} // end of class <<<Main>$>b__18>d

		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>b__3>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>t__builder'
			.field public class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			.field public class Program/'<>c__DisplayClass0_0' '<>4__this'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<>u__1'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x4370
				// Header size: 12
				// Code size: 356 (0x164)
				.maxstack 6
				.locals init (
					[0] int32,
					[1] class Program/'<>c__DisplayClass0_0',
					[2] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[3] bool,
					[4] bool,
					[5] string,
					[6] valuetype [System.Runtime]System.Nullable`1<valuetype [System.Runtime]System.DateTimeOffset>,
					[7] valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues,
					[8] class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult,
					[9] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>,
					[10] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'
				IL_0006: stloc.0
				IL_0007: ldarg.0
				IL_0008: ldfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>4__this'
				IL_000d: stloc.1
				.try
				{
					IL_000e: ldloc.0
					IL_000f: brfalse IL_010b

					IL_0014: ldarg.0
					IL_0015: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::ctx
					IL_001a: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_001f: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
					IL_0024: ldstr "ReturnUrl"
					IL_0029: callvirt instance bool [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::ContainsKey(string)
					IL_002e: stloc.3
					IL_002f: ldarg.0
					IL_0030: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::ctx
					IL_0035: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_003a: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
					IL_003f: ldstr "secret"
					IL_0044: callvirt instance bool [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::ContainsKey(string)
					IL_0049: stloc.s 4
					IL_004b: ldloc.3
					IL_004c: brtrue.s IL_0089

					IL_004e: ldloc.s 4
					IL_0050: brtrue.s IL_0089

					IL_0052: ldloc.1
					IL_0053: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
					IL_0058: callvirt instance class [Microsoft.AspNetCore.Hosting.Abstractions]Microsoft.AspNetCore.Hosting.IWebHostEnvironment [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication::get_Environment()
					IL_005d: callvirt instance string [Microsoft.AspNetCore.Hosting.Abstractions]Microsoft.AspNetCore.Hosting.IWebHostEnvironment::get_WebRootPath()
					IL_0062: ldstr "login.html"
					IL_0067: call string [System.Runtime]System.IO.Path::Combine(string, string)
					IL_006c: ldstr "text/html"
					IL_0071: ldnull
					IL_0072: ldloca.s 6
					IL_0074: initobj valuetype [System.Runtime]System.Nullable`1<valuetype [System.Runtime]System.DateTimeOffset>
					IL_007a: ldloc.s 6
					IL_007c: ldnull
					IL_007d: ldc.i4.0
					IL_007e: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::File(string, string, string, valuetype [System.Runtime]System.Nullable`1<valuetype [System.Runtime]System.DateTimeOffset>, class [Microsoft.Net.Http.Headers]Microsoft.Net.Http.Headers.EntityTagHeaderValue, bool)
					IL_0083: stloc.2
					IL_0084: leave IL_014f

					IL_0089: ldarg.0
					IL_008a: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::ctx
					IL_008f: callvirt instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext::get_Request()
					IL_0094: callvirt instance class [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpRequest::get_Query()
					IL_0099: ldstr "secret"
					IL_009e: callvirt instance valuetype [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues [Microsoft.AspNetCore.Http.Features]Microsoft.AspNetCore.Http.IQueryCollection::get_Item(string)
					IL_00a3: stloc.s 7
					IL_00a5: ldloca.s 7
					IL_00a7: constrained. [Microsoft.Extensions.Primitives]Microsoft.Extensions.Primitives.StringValues
					IL_00ad: callvirt instance string [System.Runtime]System.Object::ToString()
					IL_00b2: ldloc.1
					IL_00b3: ldfld string Program/'<>c__DisplayClass0_0'::adminSecret
					IL_00b8: call bool [System.Runtime]System.String::op_Equality(string, string)
					IL_00bd: brtrue.s IL_00c6

					IL_00bf: ldstr "user"
					IL_00c4: br.s IL_00cb

					IL_00c6: ldstr "admin"

					IL_00cb: stloc.s 5
					IL_00cd: ldarg.0
					IL_00ce: ldfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::ctx
					IL_00d3: ldloc.s 5
					IL_00d5: call class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program::'<<Main>$>g__SignInAs|0_2'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, string)
					IL_00da: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::GetAwaiter()
					IL_00df: stloc.s 9
					IL_00e1: ldloca.s 9
					IL_00e3: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_IsCompleted()
					IL_00e8: brtrue.s IL_0128

					IL_00ea: ldarg.0
					IL_00eb: ldc.i4.0
					IL_00ec: dup
					IL_00ed: stloc.0
					IL_00ee: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'
					IL_00f3: ldarg.0
					IL_00f4: ldloc.s 9
					IL_00f6: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>u__1'
					IL_00fb: ldarg.0
					IL_00fc: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
					IL_0101: ldloca.s 9
					IL_0103: ldarg.0
					IL_0104: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>, valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'>(!!0&, !!1&)
					IL_0109: leave.s IL_0163

					IL_010b: ldarg.0
					IL_010c: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>u__1'
					IL_0111: stloc.s 9
					IL_0113: ldarg.0
					IL_0114: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>u__1'
					IL_0119: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>
					IL_011f: ldarg.0
					IL_0120: ldc.i4.m1
					IL_0121: dup
					IL_0122: stloc.0
					IL_0123: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'

					IL_0128: ldloca.s 9
					IL_012a: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::GetResult()
					IL_012f: stloc.s 8
					IL_0131: ldloc.s 8
					IL_0133: stloc.2
					IL_0134: leave.s IL_014f
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_0136: stloc.s 10
					IL_0138: ldarg.0
					IL_0139: ldc.i4.s -2
					IL_013b: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'
					IL_0140: ldarg.0
					IL_0141: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
					IL_0146: ldloc.s 10
					IL_0148: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetException(class [System.Runtime]System.Exception)
					IL_014d: leave.s IL_0163
				} // end handler

				IL_014f: ldarg.0
				IL_0150: ldc.i4.s -2
				IL_0152: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'
				IL_0157: ldarg.0
				IL_0158: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
				IL_015d: ldloc.2
				IL_015e: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetResult(!0)

				IL_0163: ret
			} // end of method '<<<Main>$>b__3>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x44fc
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>b__3>d'::SetStateMachine

		} // end of class <<<Main>$>b__3>d


		// Fields
		.field public class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication app
		.field public string adminSecret
		.field public string internalFlag
		.field public uint8[] capabilityKey
		.field public string resourcePath
		.field public class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord> tokenStore
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 03 00 00 00 00 01 01 00 00
		)
		.field public class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string> submitQueue
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
			01 00 02 00 00 00 00 01 00 00
		)

		// Methods
		.method public hidebysig specialname rtspecialname 
			instance void .ctor () cil managed 
		{
			// Method begins at RVA 0x2f43
			// Header size: 1
			// Code size: 7 (0x7)
			.maxstack 8

			IL_0000: ldarg.0
			IL_0001: call instance void [System.Runtime]System.Object::.ctor()
			IL_0006: ret
		} // end of method '<>c__DisplayClass0_0'::.ctor

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<<Main>$>b__3' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 2d 50 72 6f 67 72 61 6d 2b 3c 3e 63 5f 5f
				44 69 73 70 6c 61 79 43 6c 61 73 73 30 5f 30 2b
				3c 3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 33 3e 64
				00 00
			)
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x2f4c
			// Header size: 12
			// Code size: 63 (0x3f)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.0
			IL_000f: stfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>4__this'
			IL_0014: ldloca.s 0
			IL_0016: ldarg.1
			IL_0017: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::ctx
			IL_001c: ldloca.s 0
			IL_001e: ldc.i4.m1
			IL_001f: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>1__state'
			IL_0024: ldloca.s 0
			IL_0026: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
			IL_002b: ldloca.s 0
			IL_002d: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Start<valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'>(!!0&)
			IL_0032: ldloca.s 0
			IL_0034: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__3>d'::'<>t__builder'
			IL_0039: call instance class [System.Runtime]System.Threading.Tasks.Task`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_Task()
			IL_003e: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__3'

		.method assembly hidebysig 
			instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult '<<Main>$>b__7' () cil managed 
		{
			// Method begins at RVA 0x2f98
			// Header size: 12
			// Code size: 23 (0x17)
			.maxstack 4
			.locals init (
				[0] valuetype [System.Runtime]System.Nullable`1<int32>
			)

			IL_0000: ldarg.0
			IL_0001: ldfld string Program/'<>c__DisplayClass0_0'::internalFlag
			IL_0006: ldnull
			IL_0007: ldnull
			IL_0008: ldloca.s 0
			IL_000a: initobj valuetype [System.Runtime]System.Nullable`1<int32>
			IL_0010: ldloc.0
			IL_0011: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Text(string, string, class [System.Runtime]System.Text.Encoding, valuetype [System.Runtime]System.Nullable`1<int32>)
			IL_0016: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__7'

		.method assembly hidebysig 
			instance string '<<Main>$>g__SignCapability|11' (
				string resource,
				string token,
				string nonce,
				int64 ts
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x2fbc
			// Header size: 12
			// Code size: 60 (0x3c)
			.maxstack 6
			.locals init (
				[0] class [System.Security.Cryptography]System.Security.Cryptography.HMACSHA256,
				[1] uint8[],
				[2] string
			)

			IL_0000: ldarg.0
			IL_0001: ldfld uint8[] Program/'<>c__DisplayClass0_0'::capabilityKey
			IL_0006: newobj instance void [System.Security.Cryptography]System.Security.Cryptography.HMACSHA256::.ctor(uint8[])
			IL_000b: stloc.0
			.try
			{
				IL_000c: ldloc.0
				IL_000d: call class [System.Runtime]System.Text.Encoding [System.Runtime]System.Text.Encoding::get_UTF8()
				IL_0012: ldarg.1
				IL_0013: ldarg.2
				IL_0014: ldarg.3
				IL_0015: ldarg.s ts
				IL_0017: call string Program::'<<Main>$>g__CapabilityMessage|0_10'(string, string, string, int64)
				IL_001c: callvirt instance uint8[] [System.Runtime]System.Text.Encoding::GetBytes(string)
				IL_0021: callvirt instance uint8[] [System.Security.Cryptography]System.Security.Cryptography.HashAlgorithm::ComputeHash(uint8[])
				IL_0026: stloc.1
				IL_0027: ldloc.1
				IL_0028: call string Program::'<<Main>$>g__Base64UrlEncode|0_8'(uint8[])
				IL_002d: stloc.2
				IL_002e: leave.s IL_003a
			} // end .try
			finally
			{
				IL_0030: ldloc.0
				IL_0031: brfalse.s IL_0039

				IL_0033: ldloc.0
				IL_0034: callvirt instance void [System.Runtime]System.IDisposable::Dispose()

				IL_0039: endfinally
			} // end handler

			IL_003a: ldloc.2
			IL_003b: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>g__SignCapability|11'

		.method assembly hidebysig 
			instance string '<<Main>$>g__CreateCapability|12' () cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x3014
			// Header size: 12
			// Code size: 126 (0x7e)
			.maxstack 5
			.locals init (
				[0] string,
				[1] string,
				[2] int64,
				[3] string,
				[4] valuetype [System.Runtime]System.DateTimeOffset,
				[5] valuetype [System.Runtime]System.DateTime
			)

			IL_0000: ldc.i4.s 18
			IL_0002: call uint8[] [System.Security.Cryptography]System.Security.Cryptography.RandomNumberGenerator::GetBytes(int32)
			IL_0007: call string Program::'<<Main>$>g__Base64UrlEncode|0_8'(uint8[])
			IL_000c: stloc.0
			IL_000d: ldc.i4.s 12
			IL_000f: call uint8[] [System.Security.Cryptography]System.Security.Cryptography.RandomNumberGenerator::GetBytes(int32)
			IL_0014: call string Program::'<<Main>$>g__Base64UrlEncode|0_8'(uint8[])
			IL_0019: stloc.1
			IL_001a: call valuetype [System.Runtime]System.DateTimeOffset [System.Runtime]System.DateTimeOffset::get_UtcNow()
			IL_001f: stloc.s 4
			IL_0021: ldloca.s 4
			IL_0023: call instance int64 [System.Runtime]System.DateTimeOffset::ToUnixTimeSeconds()
			IL_0028: stloc.2
			IL_0029: ldarg.0
			IL_002a: ldarg.0
			IL_002b: ldfld string Program/'<>c__DisplayClass0_0'::resourcePath
			IL_0030: ldloc.0
			IL_0031: ldloc.1
			IL_0032: ldloc.2
			IL_0033: call instance string Program/'<>c__DisplayClass0_0'::'<<Main>$>g__SignCapability|11'(string, string, string, int64)
			IL_0038: stloc.3
			IL_0039: ldarg.0
			IL_003a: ldfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord> Program/'<>c__DisplayClass0_0'::tokenStore
			IL_003f: ldloc.0
			IL_0040: call valuetype [System.Runtime]System.DateTime [System.Runtime]System.DateTime::get_UtcNow()
			IL_0045: stloc.s 5
			IL_0047: ldloca.s 5
			IL_0049: ldc.r8 45
			IL_0052: call instance valuetype [System.Runtime]System.DateTime [System.Runtime]System.DateTime::AddSeconds(float64)
			IL_0057: ldloc.1
			IL_0058: ldloc.2
			IL_0059: newobj instance void TokenRecord::.ctor(valuetype [System.Runtime]System.DateTime, string, int64)
			IL_005e: callvirt instance void class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord>::set_Item(!0, !1)
			IL_0063: ldarg.0
			IL_0064: ldfld string Program/'<>c__DisplayClass0_0'::resourcePath
			IL_0069: ldloc.0
			IL_006a: ldloc.1
			IL_006b: ldloc.2
			IL_006c: ldloc.3
			IL_006d: newobj instance void Capability::.ctor(string, string, string, int64, string)
			IL_0072: ldnull
			IL_0073: call uint8[] [System.Text.Json]System.Text.Json.JsonSerializer::SerializeToUtf8Bytes<class Capability>(!!0, class [System.Text.Json]System.Text.Json.JsonSerializerOptions)
			IL_0078: call string Program::'<<Main>$>g__Base64UrlEncode|0_8'(uint8[])
			IL_007d: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>g__CreateCapability|12'

		.method assembly hidebysig 
			instance bool '<<Main>$>g__TryReadCapability|13' (
				string packed,
				[out] class Capability& capability,
				[out] string& 'error'
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			// Method begins at RVA 0x30a0
			// Header size: 12
			// Code size: 396 (0x18c)
			.maxstack 6
			.locals init (
				[0] int64,
				[1] string,
				[2] class TokenRecord,
				[3] bool,
				[4] valuetype [System.Runtime]System.DateTimeOffset
			)

			IL_0000: ldarg.2
			IL_0001: ldstr ""
			IL_0006: ldstr ""
			IL_000b: ldstr ""
			IL_0010: ldc.i4.0
			IL_0011: conv.i8
			IL_0012: ldstr ""
			IL_0017: newobj instance void Capability::.ctor(string, string, string, int64, string)
			IL_001c: stind.ref
			IL_001d: ldarg.3
			IL_001e: ldstr "invalid capability"
			IL_0023: stind.ref
			IL_0024: ldarg.1
			IL_0025: call bool [System.Runtime]System.String::IsNullOrWhiteSpace(string)
			IL_002a: brtrue.s IL_0039

			IL_002c: ldarg.1
			IL_002d: callvirt instance int32 [System.Runtime]System.String::get_Length()
			IL_0032: ldc.i4 1024
			IL_0037: ble.s IL_003b

			IL_0039: ldc.i4.0
			IL_003a: ret

			IL_003b: nop
			.try
			{
				IL_003c: ldarg.2
				IL_003d: ldarg.1
				IL_003e: call uint8[] Program::'<<Main>$>g__Base64UrlDecode|0_9'(string)
				IL_0043: call valuetype [System.Runtime]System.ReadOnlySpan`1<!0> valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>::op_Implicit(!0[])
				IL_0048: ldnull
				IL_0049: call !!0 [System.Text.Json]System.Text.Json.JsonSerializer::Deserialize<class Capability>(valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>, class [System.Text.Json]System.Text.Json.JsonSerializerOptions)
				IL_004e: dup
				IL_004f: brtrue.s IL_0054

				IL_0051: pop
				IL_0052: ldarg.2
				IL_0053: ldind.ref

				IL_0054: stind.ref
				IL_0055: leave.s IL_005f
			} // end .try
			catch [System.Runtime]System.Object
			{
				IL_0057: pop
				IL_0058: ldc.i4.0
				IL_0059: stloc.3
				IL_005a: leave IL_018a
			} // end handler

			IL_005f: ldarg.2
			IL_0060: ldind.ref
			IL_0061: callvirt instance string Capability::get_r()
			IL_0066: ldarg.0
			IL_0067: ldfld string Program/'<>c__DisplayClass0_0'::resourcePath
			IL_006c: call bool [System.Runtime]System.String::op_Inequality(string, string)
			IL_0071: brfalse.s IL_007c

			IL_0073: ldarg.3
			IL_0074: ldstr "wrong resource"
			IL_0079: stind.ref
			IL_007a: ldc.i4.0
			IL_007b: ret

			IL_007c: ldarg.2
			IL_007d: ldind.ref
			IL_007e: callvirt instance string Capability::get_t()
			IL_0083: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
			IL_0088: brtrue.s IL_00a6

			IL_008a: ldarg.2
			IL_008b: ldind.ref
			IL_008c: callvirt instance string Capability::get_n()
			IL_0091: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
			IL_0096: brtrue.s IL_00a6

			IL_0098: ldarg.2
			IL_0099: ldind.ref
			IL_009a: callvirt instance string Capability::get_sig()
			IL_009f: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
			IL_00a4: brfalse.s IL_00a8

			IL_00a6: ldc.i4.0
			IL_00a7: ret

			IL_00a8: call valuetype [System.Runtime]System.DateTimeOffset [System.Runtime]System.DateTimeOffset::get_UtcNow()
			IL_00ad: stloc.s 4
			IL_00af: ldloca.s 4
			IL_00b1: call instance int64 [System.Runtime]System.DateTimeOffset::ToUnixTimeSeconds()
			IL_00b6: stloc.0
			IL_00b7: ldarg.2
			IL_00b8: ldind.ref
			IL_00b9: callvirt instance int64 Capability::get_ts()
			IL_00be: ldloc.0
			IL_00bf: ldc.i4.s 60
			IL_00c1: conv.i8
			IL_00c2: sub
			IL_00c3: blt.s IL_00d3

			IL_00c5: ldarg.2
			IL_00c6: ldind.ref
			IL_00c7: callvirt instance int64 Capability::get_ts()
			IL_00cc: ldloc.0
			IL_00cd: ldc.i4.s 60
			IL_00cf: conv.i8
			IL_00d0: add
			IL_00d1: ble.s IL_00dc

			IL_00d3: ldarg.3
			IL_00d4: ldstr "stale capability"
			IL_00d9: stind.ref
			IL_00da: ldc.i4.0
			IL_00db: ret

			IL_00dc: ldarg.0
			IL_00dd: ldarg.2
			IL_00de: ldind.ref
			IL_00df: callvirt instance string Capability::get_r()
			IL_00e4: ldarg.2
			IL_00e5: ldind.ref
			IL_00e6: callvirt instance string Capability::get_t()
			IL_00eb: ldarg.2
			IL_00ec: ldind.ref
			IL_00ed: callvirt instance string Capability::get_n()
			IL_00f2: ldarg.2
			IL_00f3: ldind.ref
			IL_00f4: callvirt instance int64 Capability::get_ts()
			IL_00f9: call instance string Program/'<>c__DisplayClass0_0'::'<<Main>$>g__SignCapability|11'(string, string, string, int64)
			IL_00fe: stloc.1
			.try
			{
				IL_00ff: ldloc.1
				IL_0100: call uint8[] Program::'<<Main>$>g__Base64UrlDecode|0_9'(string)
				IL_0105: call valuetype [System.Runtime]System.ReadOnlySpan`1<!0> valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>::op_Implicit(!0[])
				IL_010a: ldarg.2
				IL_010b: ldind.ref
				IL_010c: callvirt instance string Capability::get_sig()
				IL_0111: call uint8[] Program::'<<Main>$>g__Base64UrlDecode|0_9'(string)
				IL_0116: call valuetype [System.Runtime]System.ReadOnlySpan`1<!0> valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>::op_Implicit(!0[])
				IL_011b: call bool [System.Security.Cryptography]System.Security.Cryptography.CryptographicOperations::FixedTimeEquals(valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>, valuetype [System.Runtime]System.ReadOnlySpan`1<uint8>)
				IL_0120: brtrue.s IL_012d

				IL_0122: ldarg.3
				IL_0123: ldstr "bad signature"
				IL_0128: stind.ref
				IL_0129: ldc.i4.0
				IL_012a: stloc.3
				IL_012b: leave.s IL_018a

				IL_012d: leave.s IL_0134
			} // end .try
			catch [System.Runtime]System.Object
			{
				IL_012f: pop
				IL_0130: ldc.i4.0
				IL_0131: stloc.3
				IL_0132: leave.s IL_018a
			} // end handler

			IL_0134: ldarg.0
			IL_0135: ldfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord> Program/'<>c__DisplayClass0_0'::tokenStore
			IL_013a: ldarg.2
			IL_013b: ldind.ref
			IL_013c: callvirt instance string Capability::get_t()
			IL_0141: ldloca.s 2
			IL_0143: callvirt instance bool class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord>::TryRemove(!0, !1&)
			IL_0148: brfalse.s IL_017f

			IL_014a: ldloc.2
			IL_014b: callvirt instance valuetype [System.Runtime]System.DateTime TokenRecord::get_Expiry()
			IL_0150: call valuetype [System.Runtime]System.DateTime [System.Runtime]System.DateTime::get_UtcNow()
			IL_0155: call bool [System.Runtime]System.DateTime::op_LessThan(valuetype [System.Runtime]System.DateTime, valuetype [System.Runtime]System.DateTime)
			IL_015a: brtrue.s IL_017f

			IL_015c: ldloc.2
			IL_015d: callvirt instance string TokenRecord::get_Nonce()
			IL_0162: ldarg.2
			IL_0163: ldind.ref
			IL_0164: callvirt instance string Capability::get_n()
			IL_0169: call bool [System.Runtime]System.String::op_Inequality(string, string)
			IL_016e: brtrue.s IL_017f

			IL_0170: ldloc.2
			IL_0171: callvirt instance int64 TokenRecord::get_Timestamp()
			IL_0176: ldarg.2
			IL_0177: ldind.ref
			IL_0178: callvirt instance int64 Capability::get_ts()
			IL_017d: beq.s IL_0188

			IL_017f: ldarg.3
			IL_0180: ldstr "expired or used capability"
			IL_0185: stind.ref
			IL_0186: ldc.i4.0
			IL_0187: ret

			IL_0188: ldc.i4.1
			IL_0189: ret

			IL_018a: ldloc.3
			IL_018b: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>g__TryReadCapability|13'

		.method assembly hidebysig 
			instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult '<<Main>$>b__14' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x3254
			// Header size: 12
			// Code size: 28 (0x1c)
			.maxstack 4
			.locals init (
				[0] valuetype [System.Runtime]System.Nullable`1<int32>
			)

			IL_0000: ldarg.0
			IL_0001: call instance string Program/'<>c__DisplayClass0_0'::'<<Main>$>g__CreateCapability|12'()
			IL_0006: newobj instance void class '<>f__AnonymousType0`1'<string>::.ctor(!0)
			IL_000b: ldnull
			IL_000c: ldnull
			IL_000d: ldloca.s 0
			IL_000f: initobj valuetype [System.Runtime]System.Nullable`1<int32>
			IL_0015: ldloc.0
			IL_0016: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult [Microsoft.AspNetCore.Http.Results]Microsoft.AspNetCore.Http.Results::Json<class '<>f__AnonymousType0`1'<string>>(!!0, class [System.Text.Json]System.Text.Json.JsonSerializerOptions, string, valuetype [System.Runtime]System.Nullable`1<int32>)
			IL_001b: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__14'

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<<Main>$>b__15' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 2e 50 72 6f 67 72 61 6d 2b 3c 3e 63 5f 5f
				44 69 73 70 6c 61 79 43 6c 61 73 73 30 5f 30 2b
				3c 3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 31 35 3e
				64 00 00
			)
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x327c
			// Header size: 12
			// Code size: 63 (0x3f)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.0
			IL_000f: stfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>4__this'
			IL_0014: ldloca.s 0
			IL_0016: ldarg.1
			IL_0017: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::ctx
			IL_001c: ldloca.s 0
			IL_001e: ldc.i4.m1
			IL_001f: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>1__state'
			IL_0024: ldloca.s 0
			IL_0026: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
			IL_002b: ldloca.s 0
			IL_002d: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Start<valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'>(!!0&)
			IL_0032: ldloca.s 0
			IL_0034: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__15>d'::'<>t__builder'
			IL_0039: call instance class [System.Runtime]System.Threading.Tasks.Task`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_Task()
			IL_003e: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__15'

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<<Main>$>b__17' (
				class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx
			) cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 2e 50 72 6f 67 72 61 6d 2b 3c 3e 63 5f 5f
				44 69 73 70 6c 61 79 43 6c 61 73 73 30 5f 30 2b
				3c 3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 31 37 3e
				64 00 00
			)
			.param [1]
				.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
					01 00 01 00 00
				)
			// Method begins at RVA 0x32c8
			// Header size: 12
			// Code size: 63 (0x3f)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.0
			IL_000f: stfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>4__this'
			IL_0014: ldloca.s 0
			IL_0016: ldarg.1
			IL_0017: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::ctx
			IL_001c: ldloca.s 0
			IL_001e: ldc.i4.m1
			IL_001f: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>1__state'
			IL_0024: ldloca.s 0
			IL_0026: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
			IL_002b: ldloca.s 0
			IL_002d: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Start<valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'>(!!0&)
			IL_0032: ldloca.s 0
			IL_0034: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__17>d'::'<>t__builder'
			IL_0039: call instance class [System.Runtime]System.Threading.Tasks.Task`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_Task()
			IL_003e: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__17'

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task '<<Main>$>b__18' () cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 02 00 00
			)
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 2e 50 72 6f 67 72 61 6d 2b 3c 3e 63 5f 5f
				44 69 73 70 6c 61 79 43 6c 61 73 73 30 5f 30 2b
				3c 3c 3c 4d 61 69 6e 3e 24 3e 62 5f 5f 31 38 3e
				64 00 00
			)
			// Method begins at RVA 0x3314
			// Header size: 12
			// Code size: 55 (0x37)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.0
			IL_000f: stfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>4__this'
			IL_0014: ldloca.s 0
			IL_0016: ldc.i4.m1
			IL_0017: stfld int32 Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>1__state'
			IL_001c: ldloca.s 0
			IL_001e: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
			IL_0023: ldloca.s 0
			IL_0025: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Start<valuetype Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'>(!!0&)
			IL_002a: ldloca.s 0
			IL_002c: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_0'/'<<<Main>$>b__18>d'::'<>t__builder'
			IL_0031: call instance class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::get_Task()
			IL_0036: ret
		} // end of method '<>c__DisplayClass0_0'::'<<Main>$>b__18'

	} // end of class <>c__DisplayClass0_0

	.class nested private auto ansi sealed beforefieldinit '<>c__DisplayClass0_1'
		extends [System.Runtime]System.Object
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Nested Types
		.class nested private auto ansi sealed beforefieldinit '<<<Main>$>g__EnsureLoggedIn|20>d'
			extends [System.Runtime]System.ValueType
			implements [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine
		{
			// Fields
			.field public int32 '<>1__state'
			.field public valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder '<>t__builder'
			.field public class Program/'<>c__DisplayClass0_1' '<>4__this'
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> '<>u__1'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)
			.field private valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> '<>u__2'
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8[]) = (
				01 00 02 00 00 00 00 01 00 00
			)

			// Methods
			.method private final hidebysig newslot virtual 
				instance void MoveNext () cil managed 
			{
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::MoveNext()
				// Method begins at RVA 0x450c
				// Header size: 12
				// Code size: 428 (0x1ac)
				.maxstack 3
				.locals init (
					[0] int32,
					[1] class Program/'<>c__DisplayClass0_1',
					[2] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[3] string,
					[4] class [System.Net.Http]System.Net.Http.HttpResponseMessage,
					[5] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[6] string,
					[7] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>,
					[8] valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>,
					[9] class [System.Runtime]System.Exception
				)

				IL_0000: ldarg.0
				IL_0001: ldfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
				IL_0006: stloc.0
				IL_0007: ldarg.0
				IL_0008: ldfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>4__this'
				IL_000d: stloc.1
				.try
				{
					IL_000e: ldloc.0
					IL_000f: switch (IL_0064, IL_00cc, IL_0158)

					IL_0020: ldloc.1
					IL_0021: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
					IL_0026: ldstr "http://127.0.0.1:5000/whoami"
					IL_002b: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::GetAsync(string)
					IL_0030: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
					IL_0035: stloc.s 5
					IL_0037: ldloca.s 5
					IL_0039: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
					IL_003e: brtrue.s IL_0081

					IL_0040: ldarg.0
					IL_0041: ldc.i4.0
					IL_0042: dup
					IL_0043: stloc.0
					IL_0044: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
					IL_0049: ldarg.0
					IL_004a: ldloc.s 5
					IL_004c: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_0051: ldarg.0
					IL_0052: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
					IL_0057: ldloca.s 5
					IL_0059: ldarg.0
					IL_005a: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'>(!!0&, !!1&)
					IL_005f: leave IL_01ab

					IL_0064: ldarg.0
					IL_0065: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_006a: stloc.s 5
					IL_006c: ldarg.0
					IL_006d: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_0072: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
					IL_0078: ldarg.0
					IL_0079: ldc.i4.m1
					IL_007a: dup
					IL_007b: stloc.0
					IL_007c: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'

					IL_0081: ldloca.s 5
					IL_0083: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
					IL_0088: stloc.s 4
					IL_008a: ldloc.s 4
					IL_008c: stloc.2
					IL_008d: ldloc.2
					IL_008e: callvirt instance class [System.Net.Http]System.Net.Http.HttpContent [System.Net.Http]System.Net.Http.HttpResponseMessage::get_Content()
					IL_0093: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<string> [System.Net.Http]System.Net.Http.HttpContent::ReadAsStringAsync()
					IL_0098: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<string>::GetAwaiter()
					IL_009d: stloc.s 7
					IL_009f: ldloca.s 7
					IL_00a1: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::get_IsCompleted()
					IL_00a6: brtrue.s IL_00e9

					IL_00a8: ldarg.0
					IL_00a9: ldc.i4.1
					IL_00aa: dup
					IL_00ab: stloc.0
					IL_00ac: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
					IL_00b1: ldarg.0
					IL_00b2: ldloc.s 7
					IL_00b4: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__2'
					IL_00b9: ldarg.0
					IL_00ba: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
					IL_00bf: ldloca.s 7
					IL_00c1: ldarg.0
					IL_00c2: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>, valuetype Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'>(!!0&, !!1&)
					IL_00c7: leave IL_01ab

					IL_00cc: ldarg.0
					IL_00cd: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__2'
					IL_00d2: stloc.s 7
					IL_00d4: ldarg.0
					IL_00d5: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__2'
					IL_00da: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>
					IL_00e0: ldarg.0
					IL_00e1: ldc.i4.m1
					IL_00e2: dup
					IL_00e3: stloc.0
					IL_00e4: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'

					IL_00e9: ldloca.s 7
					IL_00eb: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<string>::GetResult()
					IL_00f0: stloc.s 6
					IL_00f2: ldloc.s 6
					IL_00f4: stloc.3
					IL_00f5: ldloc.3
					IL_00f6: ldstr "admin:"
					IL_00fb: callvirt instance bool [System.Runtime]System.String::StartsWith(string)
					IL_0100: brtrue.s IL_017d

					IL_0102: ldloc.1
					IL_0103: ldfld class [System.Net.Http]System.Net.Http.HttpClient Program/'<>c__DisplayClass0_1'::http
					IL_0108: ldstr "http://127.0.0.1:5000/login?secret="
					IL_010d: ldloc.1
					IL_010e: ldfld class Program/'<>c__DisplayClass0_0' Program/'<>c__DisplayClass0_1'::'CS$<>8__locals1'
					IL_0113: ldfld string Program/'<>c__DisplayClass0_0'::adminSecret
					IL_0118: call string [System.Runtime]System.Uri::EscapeDataString(string)
					IL_011d: call string [System.Runtime]System.String::Concat(string, string)
					IL_0122: callvirt instance class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> [System.Net.Http]System.Net.Http.HttpClient::GetAsync(string)
					IL_0127: callvirt instance valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<!0> class [System.Runtime]System.Threading.Tasks.Task`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetAwaiter()
					IL_012c: stloc.s 8
					IL_012e: ldloca.s 8
					IL_0130: call instance bool valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::get_IsCompleted()
					IL_0135: brtrue.s IL_0175

					IL_0137: ldarg.0
					IL_0138: ldc.i4.2
					IL_0139: dup
					IL_013a: stloc.0
					IL_013b: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
					IL_0140: ldarg.0
					IL_0141: ldloc.s 8
					IL_0143: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_0148: ldarg.0
					IL_0149: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
					IL_014e: ldloca.s 8
					IL_0150: ldarg.0
					IL_0151: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::AwaitUnsafeOnCompleted<valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>, valuetype Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'>(!!0&, !!1&)
					IL_0156: leave.s IL_01ab

					IL_0158: ldarg.0
					IL_0159: ldfld valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_015e: stloc.s 8
					IL_0160: ldarg.0
					IL_0161: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage> Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>u__1'
					IL_0166: initobj valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>
					IL_016c: ldarg.0
					IL_016d: ldc.i4.m1
					IL_016e: dup
					IL_016f: stloc.0
					IL_0170: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'

					IL_0175: ldloca.s 8
					IL_0177: call instance !0 valuetype [System.Runtime]System.Runtime.CompilerServices.TaskAwaiter`1<class [System.Net.Http]System.Net.Http.HttpResponseMessage>::GetResult()
					IL_017c: pop

					IL_017d: leave.s IL_0198
				} // end .try
				catch [System.Runtime]System.Exception
				{
					IL_017f: stloc.s 9
					IL_0181: ldarg.0
					IL_0182: ldc.i4.s -2
					IL_0184: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
					IL_0189: ldarg.0
					IL_018a: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
					IL_018f: ldloc.s 9
					IL_0191: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetException(class [System.Runtime]System.Exception)
					IL_0196: leave.s IL_01ab
				} // end handler

				IL_0198: ldarg.0
				IL_0199: ldc.i4.s -2
				IL_019b: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
				IL_01a0: ldarg.0
				IL_01a1: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
				IL_01a6: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetResult()

				IL_01ab: ret
			} // end of method '<<<Main>$>g__EnsureLoggedIn|20>d'::MoveNext

			.method private final hidebysig newslot virtual 
				instance void SetStateMachine (
					class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine stateMachine
				) cil managed 
			{
				.custom instance void [System.Runtime]System.Diagnostics.DebuggerHiddenAttribute::.ctor() = (
					01 00 00 00
				)
				.override method instance void [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				.param [1]
					.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
						01 00 01 00 00
					)
				// Method begins at RVA 0x46e0
				// Header size: 1
				// Code size: 13 (0xd)
				.maxstack 8

				IL_0000: ldarg.0
				IL_0001: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
				IL_0006: ldarg.1
				IL_0007: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::SetStateMachine(class [System.Runtime]System.Runtime.CompilerServices.IAsyncStateMachine)
				IL_000c: ret
			} // end of method '<<<Main>$>g__EnsureLoggedIn|20>d'::SetStateMachine

		} // end of class <<<Main>$>g__EnsureLoggedIn|20>d


		// Fields
		.field public class [System.Net.Http]System.Net.Http.HttpClient http
		.field public class Program/'<>c__DisplayClass0_0' 'CS$<>8__locals1'

		// Methods
		.method public hidebysig specialname rtspecialname 
			instance void .ctor () cil managed 
		{
			// Method begins at RVA 0x3357
			// Header size: 1
			// Code size: 7 (0x7)
			.maxstack 8

			IL_0000: ldarg.0
			IL_0001: call instance void [System.Runtime]System.Object::.ctor()
			IL_0006: ret
		} // end of method '<>c__DisplayClass0_1'::.ctor

		.method assembly hidebysig 
			instance class [System.Runtime]System.Threading.Tasks.Task '<<Main>$>g__EnsureLoggedIn|20' () cil managed 
		{
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
				01 00 01 00 00
			)
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
				01 00 3d 50 72 6f 67 72 61 6d 2b 3c 3e 63 5f 5f
				44 69 73 70 6c 61 79 43 6c 61 73 73 30 5f 31 2b
				3c 3c 3c 4d 61 69 6e 3e 24 3e 67 5f 5f 45 6e 73
				75 72 65 4c 6f 67 67 65 64 49 6e 7c 32 30 3e 64
				00 00
			)
			// Method begins at RVA 0x3360
			// Header size: 12
			// Code size: 55 (0x37)
			.maxstack 2
			.locals init (
				[0] valuetype Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'
			)

			IL_0000: ldloca.s 0
			IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Create()
			IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
			IL_000c: ldloca.s 0
			IL_000e: ldarg.0
			IL_000f: stfld class Program/'<>c__DisplayClass0_1' Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>4__this'
			IL_0014: ldloca.s 0
			IL_0016: ldc.i4.m1
			IL_0017: stfld int32 Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>1__state'
			IL_001c: ldloca.s 0
			IL_001e: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
			IL_0023: ldloca.s 0
			IL_0025: call instance void [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::Start<valuetype Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'>(!!0&)
			IL_002a: ldloca.s 0
			IL_002c: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder Program/'<>c__DisplayClass0_1'/'<<<Main>$>g__EnsureLoggedIn|20>d'::'<>t__builder'
			IL_0031: call instance class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder::get_Task()
			IL_0036: ret
		} // end of method '<>c__DisplayClass0_1'::'<<Main>$>g__EnsureLoggedIn|20'

	} // end of class <>c__DisplayClass0_1


	// Methods
	.method private hidebysig static 
		void '<Main>$' (
			string[] args
		) cil managed 
	{
		// Method begins at RVA 0x2104
		// Header size: 12
		// Code size: 708 (0x2c4)
		.maxstack 5
		.entrypoint
		.locals init (
			[0] class Program/'<>c__DisplayClass0_0',
			[1] string,
			[2] class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder,
			[3] class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder,
			[4] class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication,
			[5] valuetype [System.Runtime]System.Guid
		)

		IL_0000: newobj instance void Program/'<>c__DisplayClass0_0'::.ctor()
		IL_0005: stloc.0
		IL_0006: ldloc.0
		IL_0007: ldstr "ADMIN_SECRET"
		IL_000c: call string [System.Runtime]System.Environment::GetEnvironmentVariable(string)
		IL_0011: dup
		IL_0012: brtrue.s IL_0028

		IL_0014: pop
		IL_0015: call valuetype [System.Runtime]System.Guid [System.Runtime]System.Guid::NewGuid()
		IL_001a: stloc.s 5
		IL_001c: ldloca.s 5
		IL_001e: ldstr "N"
		IL_0023: call instance string [System.Runtime]System.Guid::ToString(string)

		IL_0028: stfld string Program/'<>c__DisplayClass0_0'::adminSecret
		IL_002d: ldstr "FLAG"
		IL_0032: call string [System.Runtime]System.Environment::GetEnvironmentVariable(string)
		IL_0037: dup
		IL_0038: brtrue.s IL_0040

		IL_003a: pop
		IL_003b: ldstr "NHNC{TEST}"

		IL_0040: stloc.1
		IL_0041: ldarg.0
		IL_0042: call class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication::CreateBuilder(string[])
		IL_0047: stloc.2
		IL_0048: ldloc.2
		IL_0049: callvirt instance class [Microsoft.Extensions.DependencyInjection.Abstractions]Microsoft.Extensions.DependencyInjection.IServiceCollection [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder::get_Services()
		IL_004e: ldstr "Cookies"
		IL_0053: call class [Microsoft.AspNetCore.Authentication]Microsoft.AspNetCore.Authentication.AuthenticationBuilder [Microsoft.AspNetCore.Authentication]Microsoft.Extensions.DependencyInjection.AuthenticationServiceCollectionExtensions::AddAuthentication(class [Microsoft.Extensions.DependencyInjection.Abstractions]Microsoft.Extensions.DependencyInjection.IServiceCollection, string)
		IL_0058: ldsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions> Program/'<>c'::'<>9__0_0'
		IL_005d: dup
		IL_005e: brtrue.s IL_0077

		IL_0060: pop
		IL_0061: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
		IL_0066: ldftn instance void Program/'<>c'::'<<Main>$>b__0_0'(class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions)
		IL_006c: newobj instance void class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions>::.ctor(object, native int)
		IL_0071: dup
		IL_0072: stsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions> Program/'<>c'::'<>9__0_0'

		IL_0077: call class [Microsoft.AspNetCore.Authentication]Microsoft.AspNetCore.Authentication.AuthenticationBuilder [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.Extensions.DependencyInjection.CookieExtensions::AddCookie(class [Microsoft.AspNetCore.Authentication]Microsoft.AspNetCore.Authentication.AuthenticationBuilder, class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authentication.Cookies]Microsoft.AspNetCore.Authentication.Cookies.CookieAuthenticationOptions>)
		IL_007c: pop
		IL_007d: ldloc.2
		IL_007e: callvirt instance class [Microsoft.Extensions.DependencyInjection.Abstractions]Microsoft.Extensions.DependencyInjection.IServiceCollection [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder::get_Services()
		IL_0083: ldsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions> Program/'<>c'::'<>9__0_1'
		IL_0088: dup
		IL_0089: brtrue.s IL_00a2

		IL_008b: pop
		IL_008c: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
		IL_0091: ldftn instance void Program/'<>c'::'<<Main>$>b__0_1'(class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions)
		IL_0097: newobj instance void class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions>::.ctor(object, native int)
		IL_009c: dup
		IL_009d: stsfld class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions> Program/'<>c'::'<>9__0_1'

		IL_00a2: call class [Microsoft.Extensions.DependencyInjection.Abstractions]Microsoft.Extensions.DependencyInjection.IServiceCollection [Microsoft.AspNetCore.Authorization.Policy]Microsoft.Extensions.DependencyInjection.PolicyServiceCollectionExtensions::AddAuthorization(class [Microsoft.Extensions.DependencyInjection.Abstractions]Microsoft.Extensions.DependencyInjection.IServiceCollection, class [System.Runtime]System.Action`1<class [Microsoft.AspNetCore.Authorization]Microsoft.AspNetCore.Authorization.AuthorizationOptions>)
		IL_00a7: pop
		IL_00a8: ldloc.0
		IL_00a9: ldloc.2
		IL_00aa: callvirt instance class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder::Build()
		IL_00af: stfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00b4: ldloc.0
		IL_00b5: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00ba: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder [Microsoft.AspNetCore.StaticFiles]Microsoft.AspNetCore.Builder.DefaultFilesExtensions::UseDefaultFiles(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder)
		IL_00bf: pop
		IL_00c0: ldloc.0
		IL_00c1: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00c6: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder [Microsoft.AspNetCore.StaticFiles]Microsoft.AspNetCore.Builder.StaticFileExtensions::UseStaticFiles(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder)
		IL_00cb: pop
		IL_00cc: ldloc.0
		IL_00cd: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00d2: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder [Microsoft.AspNetCore.Authentication]Microsoft.AspNetCore.Builder.AuthAppBuilderExtensions::UseAuthentication(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder)
		IL_00d7: pop
		IL_00d8: ldloc.0
		IL_00d9: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00de: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder [Microsoft.AspNetCore.Authorization.Policy]Microsoft.AspNetCore.Builder.AuthorizationAppBuilderExtensions::UseAuthorization(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IApplicationBuilder)
		IL_00e3: pop
		IL_00e4: ldloc.0
		IL_00e5: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_00ea: ldstr "/login"
		IL_00ef: ldloc.0
		IL_00f0: ldftn instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'::'<<Main>$>b__3'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_00f6: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>>::.ctor(object, native int)
		IL_00fb: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_0100: pop
		IL_0101: ldloc.0
		IL_0102: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_0107: ldstr "/login"
		IL_010c: ldsfld class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>> Program/'<>c'::'<>9__0_4'
		IL_0111: dup
		IL_0112: brtrue.s IL_012b

		IL_0114: pop
		IL_0115: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
		IL_011a: ldftn instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'::'<<Main>$>b__0_4'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_0120: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>>::.ctor(object, native int)
		IL_0125: dup
		IL_0126: stsfld class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>> Program/'<>c'::'<>9__0_4'

		IL_012b: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapPost(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_0130: pop
		IL_0131: ldloc.0
		IL_0132: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_0137: ldstr "/logout"
		IL_013c: ldsfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.RequestDelegate Program/'<>c'::'<>9__0_5'
		IL_0141: dup
		IL_0142: brtrue.s IL_015b

		IL_0144: pop
		IL_0145: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
		IL_014a: ldftn instance class [System.Runtime]System.Threading.Tasks.Task Program/'<>c'::'<<Main>$>b__0_5'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_0150: newobj instance void [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.RequestDelegate::.ctor(object, native int)
		IL_0155: dup
		IL_0156: stsfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.RequestDelegate Program/'<>c'::'<>9__0_5'

		IL_015b: call class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Builder.IEndpointConventionBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.RequestDelegate)
		IL_0160: pop
		IL_0161: ldloc.0
		IL_0162: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_0167: ldstr "/whoami"
		IL_016c: ldsfld class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'::'<>9__0_6'
		IL_0171: dup
		IL_0172: brtrue.s IL_018b

		IL_0174: pop
		IL_0175: ldsfld class Program/'<>c' Program/'<>c'::'<>9'
		IL_017a: ldftn instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult Program/'<>c'::'<<Main>$>b__0_6'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_0180: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::.ctor(object, native int)
		IL_0185: dup
		IL_0186: stsfld class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c'::'<>9__0_6'

		IL_018b: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_0190: pop
		IL_0191: ldloc.0
		IL_0192: ldloc.1
		IL_0193: stfld string Program/'<>c__DisplayClass0_0'::internalFlag
		IL_0198: ldc.i4.0
		IL_0199: newarr [System.Runtime]System.String
		IL_019e: call class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication::CreateBuilder(string[])
		IL_01a3: stloc.3
		IL_01a4: ldloc.3
		IL_01a5: callvirt instance class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.ConfigureWebHostBuilder [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder::get_WebHost()
		IL_01aa: ldc.i4.1
		IL_01ab: newarr [System.Runtime]System.String
		IL_01b0: dup
		IL_01b1: ldc.i4.0
		IL_01b2: ldstr "http://127.0.0.1:9000"
		IL_01b7: stelem.ref
		IL_01b8: call class [Microsoft.AspNetCore.Hosting.Abstractions]Microsoft.AspNetCore.Hosting.IWebHostBuilder [Microsoft.AspNetCore.Hosting.Abstractions]Microsoft.AspNetCore.Hosting.HostingAbstractionsWebHostBuilderExtensions::UseUrls(class [Microsoft.AspNetCore.Hosting.Abstractions]Microsoft.AspNetCore.Hosting.IWebHostBuilder, string[])
		IL_01bd: pop
		IL_01be: ldloc.3
		IL_01bf: callvirt instance class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplicationBuilder::Build()
		IL_01c4: stloc.s 4
		IL_01c6: ldloc.s 4
		IL_01c8: ldstr "/flag"
		IL_01cd: ldloc.0
		IL_01ce: ldftn instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult Program/'<>c__DisplayClass0_0'::'<<Main>$>b__7'()
		IL_01d4: newobj instance void class [System.Runtime]System.Func`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::.ctor(object, native int)
		IL_01d9: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_01de: pop
		IL_01df: ldloc.s 4
		IL_01e1: ldnull
		IL_01e2: callvirt instance class [System.Runtime]System.Threading.Tasks.Task [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication::RunAsync(string)
		IL_01e7: pop
		IL_01e8: ldloc.0
		IL_01e9: newobj instance void class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord>::.ctor()
		IL_01ee: stfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentDictionary`2<string, class TokenRecord> Program/'<>c__DisplayClass0_0'::tokenStore
		IL_01f3: ldloc.0
		IL_01f4: ldstr "/"
		IL_01f9: call valuetype [System.Runtime]System.Guid [System.Runtime]System.Guid::NewGuid()
		IL_01fe: stloc.s 5
		IL_0200: ldloca.s 5
		IL_0202: ldstr "N"
		IL_0207: call instance string [System.Runtime]System.Guid::ToString(string)
		IL_020c: ldc.i4.0
		IL_020d: ldc.i4.s 14
		IL_020f: callvirt instance string [System.Runtime]System.String::Substring(int32, int32)
		IL_0214: call string [System.Runtime]System.String::Concat(string, string)
		IL_0219: stfld string Program/'<>c__DisplayClass0_0'::resourcePath
		IL_021e: ldloc.0
		IL_021f: ldc.i4.s 32
		IL_0221: call uint8[] [System.Security.Cryptography]System.Security.Cryptography.RandomNumberGenerator::GetBytes(int32)
		IL_0226: stfld uint8[] Program/'<>c__DisplayClass0_0'::capabilityKey
		IL_022b: ldloc.0
		IL_022c: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_0231: ldstr "/admin/hint-token"
		IL_0236: ldloc.0
		IL_0237: ldftn instance class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult Program/'<>c__DisplayClass0_0'::'<<Main>$>b__14'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_023d: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::.ctor(object, native int)
		IL_0242: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_0247: ldc.i4.1
		IL_0248: newarr [System.Runtime]System.String
		IL_024d: dup
		IL_024e: ldc.i4.0
		IL_024f: ldstr "AdminOnly"
		IL_0254: stelem.ref
		IL_0255: call !!0 [Microsoft.AspNetCore.Authorization.Policy]Microsoft.AspNetCore.Builder.AuthorizationEndpointConventionBuilderExtensions::RequireAuthorization<class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder>(!!0, string[])
		IL_025a: pop
		IL_025b: ldloc.0
		IL_025c: newobj instance void class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string>::.ctor()
		IL_0261: stfld class [System.Collections.Concurrent]System.Collections.Concurrent.ConcurrentQueue`1<string> Program/'<>c__DisplayClass0_0'::submitQueue
		IL_0266: ldloc.0
		IL_0267: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_026c: ldstr "/submit"
		IL_0271: ldloc.0
		IL_0272: ldftn instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'::'<<Main>$>b__15'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_0278: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>>::.ctor(object, native int)
		IL_027d: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapPost(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_0282: pop
		IL_0283: ldloc.0
		IL_0284: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_0289: ldloc.0
		IL_028a: ldfld string Program/'<>c__DisplayClass0_0'::resourcePath
		IL_028f: ldloc.0
		IL_0290: ldftn instance class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<>c__DisplayClass0_0'::'<<Main>$>b__17'(class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext)
		IL_0296: newobj instance void class [System.Runtime]System.Func`2<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext, class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>>::.ctor(object, native int)
		IL_029b: call class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.RouteHandlerBuilder [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Builder.EndpointRouteBuilderExtensions::MapGet(class [Microsoft.AspNetCore.Routing]Microsoft.AspNetCore.Routing.IEndpointRouteBuilder, string, class [System.Runtime]System.Delegate)
		IL_02a0: pop
		IL_02a1: ldloc.0
		IL_02a2: ldftn instance class [System.Runtime]System.Threading.Tasks.Task Program/'<>c__DisplayClass0_0'::'<<Main>$>b__18'()
		IL_02a8: newobj instance void class [System.Runtime]System.Func`1<class [System.Runtime]System.Threading.Tasks.Task>::.ctor(object, native int)
		IL_02ad: call class [System.Runtime]System.Threading.Tasks.Task [System.Runtime]System.Threading.Tasks.Task::Run(class [System.Runtime]System.Func`1<class [System.Runtime]System.Threading.Tasks.Task>)
		IL_02b2: pop
		IL_02b3: ldloc.0
		IL_02b4: ldfld class [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication Program/'<>c__DisplayClass0_0'::app
		IL_02b9: ldstr "http://0.0.0.0:5000"
		IL_02be: callvirt instance void [Microsoft.AspNetCore]Microsoft.AspNetCore.Builder.WebApplication::Run(string)
		IL_02c3: ret
	} // end of method Program::'<Main>$'

	.method public hidebysig specialname rtspecialname 
		instance void .ctor () cil managed 
	{
		// Method begins at RVA 0x23d4
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call instance void [System.Runtime]System.Object::.ctor()
		IL_0006: ret
	} // end of method Program::.ctor

	.method assembly hidebysig static 
		class [System.Runtime]System.Threading.Tasks.Task`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> '<<Main>$>g__SignInAs|0_2' (
			class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext ctx,
			string role
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 01 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.AsyncStateMachineAttribute::.ctor(class [System.Runtime]System.Type) = (
			01 00 23 50 72 6f 67 72 61 6d 2b 3c 3c 3c 4d 61
			69 6e 3e 24 3e 67 5f 5f 53 69 67 6e 49 6e 41 73
			7c 30 5f 32 3e 64 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x23dc
		// Header size: 12
		// Code size: 63 (0x3f)
		.maxstack 2
		.locals init (
			[0] valuetype Program/'<<<Main>$>g__SignInAs|0_2>d'
		)

		IL_0000: ldloca.s 0
		IL_0002: call valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Create()
		IL_0007: stfld valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
		IL_000c: ldloca.s 0
		IL_000e: ldarg.0
		IL_000f: stfld class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.HttpContext Program/'<<<Main>$>g__SignInAs|0_2>d'::ctx
		IL_0014: ldloca.s 0
		IL_0016: ldarg.1
		IL_0017: stfld string Program/'<<<Main>$>g__SignInAs|0_2>d'::role
		IL_001c: ldloca.s 0
		IL_001e: ldc.i4.m1
		IL_001f: stfld int32 Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>1__state'
		IL_0024: ldloca.s 0
		IL_0026: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
		IL_002b: ldloca.s 0
		IL_002d: call instance void valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::Start<valuetype Program/'<<<Main>$>g__SignInAs|0_2>d'>(!!0&)
		IL_0032: ldloca.s 0
		IL_0034: ldflda valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult> Program/'<<<Main>$>g__SignInAs|0_2>d'::'<>t__builder'
		IL_0039: call instance class [System.Runtime]System.Threading.Tasks.Task`1<!0> valuetype [System.Runtime]System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1<class [Microsoft.AspNetCore.Http.Abstractions]Microsoft.AspNetCore.Http.IResult>::get_Task()
		IL_003e: ret
	} // end of method Program::'<<Main>$>g__SignInAs|0_2'

	.method assembly hidebysig static 
		string '<<Main>$>g__Base64UrlEncode|0_8' (
			uint8[] bytes
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 01 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2427
		// Header size: 1
		// Code size: 32 (0x20)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call string [System.Runtime]System.Convert::ToBase64String(uint8[])
		IL_0006: ldc.i4.s 61
		IL_0008: callvirt instance string [System.Runtime]System.String::TrimEnd(char)
		IL_000d: ldc.i4.s 43
		IL_000f: ldc.i4.s 45
		IL_0011: callvirt instance string [System.Runtime]System.String::Replace(char, char)
		IL_0016: ldc.i4.s 47
		IL_0018: ldc.i4.s 95
		IL_001a: callvirt instance string [System.Runtime]System.String::Replace(char, char)
		IL_001f: ret
	} // end of method Program::'<<Main>$>g__Base64UrlEncode|0_8'

	.method assembly hidebysig static 
		uint8[] '<<Main>$>g__Base64UrlDecode|0_9' (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 01 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2448
		// Header size: 12
		// Code size: 55 (0x37)
		.maxstack 5
		.locals init (
			[0] string
		)

		IL_0000: ldarg.0
		IL_0001: ldc.i4.s 45
		IL_0003: ldc.i4.s 43
		IL_0005: callvirt instance string [System.Runtime]System.String::Replace(char, char)
		IL_000a: ldc.i4.s 95
		IL_000c: ldc.i4.s 47
		IL_000e: callvirt instance string [System.Runtime]System.String::Replace(char, char)
		IL_0013: stloc.0
		IL_0014: ldloc.0
		IL_0015: ldloc.0
		IL_0016: callvirt instance int32 [System.Runtime]System.String::get_Length()
		IL_001b: ldc.i4.4
		IL_001c: ldloc.0
		IL_001d: callvirt instance int32 [System.Runtime]System.String::get_Length()
		IL_0022: ldc.i4.4
		IL_0023: rem
		IL_0024: sub
		IL_0025: ldc.i4.4
		IL_0026: rem
		IL_0027: add
		IL_0028: ldc.i4.s 61
		IL_002a: callvirt instance string [System.Runtime]System.String::PadRight(int32, char)
		IL_002f: stloc.0
		IL_0030: ldloc.0
		IL_0031: call uint8[] [System.Runtime]System.Convert::FromBase64String(string)
		IL_0036: ret
	} // end of method Program::'<<Main>$>g__Base64UrlDecode|0_9'

	.method assembly hidebysig static 
		string '<<Main>$>g__CapabilityMessage|0_10' (
			string resource,
			string token,
			string nonce,
			int64 ts
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 01 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x248c
		// Header size: 12
		// Code size: 78 (0x4e)
		.maxstack 4
		.locals init (
			[0] valuetype '<>y__InlineArray4`1'<string>
		)

		IL_0000: ldstr "\n"
		IL_0005: ldloca.s 0
		IL_0007: initobj valuetype '<>y__InlineArray4`1'<string>
		IL_000d: ldloca.s 0
		IL_000f: ldc.i4.0
		IL_0010: call !!1& '<PrivateImplementationDetails>'::InlineArrayElementRef<valuetype '<>y__InlineArray4`1'<string>, string>(!!0&, int32)
		IL_0015: ldarg.0
		IL_0016: stind.ref
		IL_0017: ldloca.s 0
		IL_0019: ldc.i4.1
		IL_001a: call !!1& '<PrivateImplementationDetails>'::InlineArrayElementRef<valuetype '<>y__InlineArray4`1'<string>, string>(!!0&, int32)
		IL_001f: ldarg.1
		IL_0020: stind.ref
		IL_0021: ldloca.s 0
		IL_0023: ldc.i4.2
		IL_0024: call !!1& '<PrivateImplementationDetails>'::InlineArrayElementRef<valuetype '<>y__InlineArray4`1'<string>, string>(!!0&, int32)
		IL_0029: ldarg.2
		IL_002a: stind.ref
		IL_002b: ldloca.s 0
		IL_002d: ldc.i4.3
		IL_002e: call !!1& '<PrivateImplementationDetails>'::InlineArrayElementRef<valuetype '<>y__InlineArray4`1'<string>, string>(!!0&, int32)
		IL_0033: ldarga.s ts
		IL_0035: call class [System.Runtime]System.Globalization.CultureInfo [System.Runtime]System.Globalization.CultureInfo::get_InvariantCulture()
		IL_003a: call instance string [System.Runtime]System.Int64::ToString(class [System.Runtime]System.IFormatProvider)
		IL_003f: stind.ref
		IL_0040: ldloca.s 0
		IL_0042: ldc.i4.4
		IL_0043: call valuetype [System.Runtime]System.ReadOnlySpan`1<!!1> '<PrivateImplementationDetails>'::InlineArrayAsReadOnlySpan<valuetype '<>y__InlineArray4`1'<string>, string>(!!0&, int32)
		IL_0048: call string [System.Runtime]System.String::Join(string, valuetype [System.Runtime]System.ReadOnlySpan`1<string>)
		IL_004d: ret
	} // end of method Program::'<<Main>$>g__CapabilityMessage|0_10'

	.method assembly hidebysig static 
		bool '<<Main>$>g__IsLoopbackHost|0_16' (
			string host
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 01 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x24e8
		// Header size: 12
		// Code size: 226 (0xe2)
		.maxstack 5
		.locals init (
			[0] class [System.Net.Primitives]System.Net.IPAddress,
			[1] class [System.Net.Primitives]System.Net.IPAddress[],
			[2] int32,
			[3] class [System.Net.Primitives]System.Net.IPAddress,
			[4] bool,
			[5] uint8[]
		)

		IL_0000: ldarg.0
		IL_0001: call bool [System.Runtime]System.String::IsNullOrEmpty(string)
		IL_0006: brfalse.s IL_000a

		IL_0008: ldc.i4.1
		IL_0009: ret

		IL_000a: ldarg.0
		IL_000b: ldc.i4.2
		IL_000c: newarr [System.Runtime]System.Char
		IL_0011: dup
		IL_0012: ldc.i4.0
		IL_0013: ldc.i4.s 91
		IL_0015: stelem.i2
		IL_0016: dup
		IL_0017: ldc.i4.1
		IL_0018: ldc.i4.s 93
		IL_001a: stelem.i2
		IL_001b: callvirt instance string [System.Runtime]System.String::Trim(char[])
		IL_0020: callvirt instance string [System.Runtime]System.String::ToLowerInvariant()
		IL_0025: starg.s host
		IL_0027: ldarg.0
		IL_0028: ldstr "localhost"
		IL_002d: call bool [System.Runtime]System.String::op_Equality(string, string)
		IL_0032: brfalse.s IL_0036

		IL_0034: ldc.i4.1
		IL_0035: ret

		IL_0036: ldarg.0
		IL_0037: ldloca.s 0
		IL_0039: call bool [System.Net.Primitives]System.Net.IPAddress::TryParse(string, class [System.Net.Primitives]System.Net.IPAddress&)
		IL_003e: brfalse.s IL_0066

		IL_0040: ldloc.0
		IL_0041: call bool [System.Net.Primitives]System.Net.IPAddress::IsLoopback(class [System.Net.Primitives]System.Net.IPAddress)
		IL_0046: brfalse.s IL_004a

		IL_0048: ldc.i4.1
		IL_0049: ret

		IL_004a: ldloc.0
		IL_004b: ldsfld class [System.Net.Primitives]System.Net.IPAddress [System.Net.Primitives]System.Net.IPAddress::Any
		IL_0050: callvirt instance bool [System.Runtime]System.Object::Equals(object)
		IL_0055: brtrue.s IL_0064

		IL_0057: ldloc.0
		IL_0058: ldsfld class [System.Net.Primitives]System.Net.IPAddress [System.Net.Primitives]System.Net.IPAddress::IPv6Any
		IL_005d: callvirt instance bool [System.Runtime]System.Object::Equals(object)
		IL_0062: brfalse.s IL_0066

		IL_0064: ldc.i4.1
		IL_0065: ret

		IL_0066: nop
		.try
		{
			IL_0067: ldarg.0
			IL_0068: call class [System.Net.Primitives]System.Net.IPAddress[] [System.Net.NameResolution]System.Net.Dns::GetHostAddresses(string)
			IL_006d: stloc.1
			IL_006e: ldc.i4.0
			IL_006f: stloc.2
			IL_0070: br.s IL_00cf
			// loop start (head: IL_00cf)
				IL_0072: ldloc.1
				IL_0073: ldloc.2
				IL_0074: ldelem.ref
				IL_0075: stloc.3
				IL_0076: ldloc.3
				IL_0077: call bool [System.Net.Primitives]System.Net.IPAddress::IsLoopback(class [System.Net.Primitives]System.Net.IPAddress)
				IL_007c: brfalse.s IL_0083

				IL_007e: ldc.i4.1
				IL_007f: stloc.s 4
				IL_0081: leave.s IL_00df

				IL_0083: ldloc.3
				IL_0084: ldsfld class [System.Net.Primitives]System.Net.IPAddress [System.Net.Primitives]System.Net.IPAddress::Any
				IL_0089: callvirt instance bool [System.Runtime]System.Object::Equals(object)
				IL_008e: brtrue.s IL_009d

				IL_0090: ldloc.3
				IL_0091: ldsfld class [System.Net.Primitives]System.Net.IPAddress [System.Net.Primitives]System.Net.IPAddress::IPv6Any
				IL_0096: callvirt instance bool [System.Runtime]System.Object::Equals(object)
				IL_009b: brfalse.s IL_00a2

				IL_009d: ldc.i4.1
				IL_009e: stloc.s 4
				IL_00a0: leave.s IL_00df

				IL_00a2: ldloc.3
				IL_00a3: callvirt instance valuetype [System.Net.Primitives]System.Net.Sockets.AddressFamily [System.Net.Primitives]System.Net.IPAddress::get_AddressFamily()
				IL_00a8: ldc.i4.2
				IL_00a9: bne.un.s IL_00cb

				IL_00ab: ldloc.3
				IL_00ac: callvirt instance uint8[] [System.Net.Primitives]System.Net.IPAddress::GetAddressBytes()
				IL_00b1: stloc.s 5
				IL_00b3: ldloc.s 5
				IL_00b5: ldc.i4.0
				IL_00b6: ldelem.u1
				IL_00b7: ldc.i4.s 127
				IL_00b9: bne.un.s IL_00c0

				IL_00bb: ldc.i4.1
				IL_00bc: stloc.s 4
				IL_00be: leave.s IL_00df

				IL_00c0: ldloc.s 5
				IL_00c2: ldc.i4.0
				IL_00c3: ldelem.u1
				IL_00c4: brtrue.s IL_00cb

				IL_00c6: ldc.i4.1
				IL_00c7: stloc.s 4
				IL_00c9: leave.s IL_00df

				IL_00cb: ldloc.2
				IL_00cc: ldc.i4.1
				IL_00cd: add
				IL_00ce: stloc.2

				IL_00cf: ldloc.2
				IL_00d0: ldloc.1
				IL_00d1: ldlen
				IL_00d2: conv.i4
				IL_00d3: blt.s IL_0072
			// end loop

			IL_00d5: leave.s IL_00dd
		} // end .try
		catch [System.Runtime]System.Object
		{
			IL_00d7: pop
			IL_00d8: ldc.i4.1
			IL_00d9: stloc.s 4
			IL_00db: leave.s IL_00df
		} // end handler

		IL_00dd: ldc.i4.0
		IL_00de: ret

		IL_00df: ldloc.s 4
		IL_00e1: ret
	} // end of method Program::'<<Main>$>g__IsLoopbackHost|0_16'

} // end of class Program

.class private auto ansi sealed beforefieldinit TokenRecord
	extends [System.Runtime]System.Object
	implements class [System.Runtime]System.IEquatable`1<class TokenRecord>
{
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
		01 00 01 00 00
	)
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
		01 00 00 00 00
	)
	.interfaceimpl type class [System.Runtime]System.IEquatable`1<class TokenRecord>
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
			01 00 00 00 00
		)

	// Fields
	.field private initonly valuetype [System.Runtime]System.DateTime '<Expiry>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly string '<Nonce>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly int64 '<Timestamp>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)

	// Methods
	.method public hidebysig specialname rtspecialname 
		instance void .ctor (
			valuetype [System.Runtime]System.DateTime Expiry,
			string Nonce,
			int64 Timestamp
		) cil managed 
	{
		// Method begins at RVA 0x25e8
		// Header size: 1
		// Code size: 28 (0x1c)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0007: ldarg.0
		IL_0008: ldarg.2
		IL_0009: stfld string TokenRecord::'<Nonce>k__BackingField'
		IL_000e: ldarg.0
		IL_000f: ldarg.3
		IL_0010: stfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_0015: ldarg.0
		IL_0016: call instance void [System.Runtime]System.Object::.ctor()
		IL_001b: ret
	} // end of method TokenRecord::.ctor

	.method private hidebysig specialname 
		instance class [System.Runtime]System.Type get_EqualityContract () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2605
		// Header size: 1
		// Code size: 11 (0xb)
		.maxstack 8

		IL_0000: ldtoken TokenRecord
		IL_0005: call class [System.Runtime]System.Type [System.Runtime]System.Type::GetTypeFromHandle(valuetype [System.Runtime]System.RuntimeTypeHandle)
		IL_000a: ret
	} // end of method TokenRecord::get_EqualityContract

	.method public hidebysig specialname 
		instance valuetype [System.Runtime]System.DateTime get_Expiry () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2611
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0006: ret
	} // end of method TokenRecord::get_Expiry

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_Expiry (
			valuetype [System.Runtime]System.DateTime 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2619
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0007: ret
	} // end of method TokenRecord::set_Expiry

	.method public hidebysig specialname 
		instance string get_Nonce () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2622
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld string TokenRecord::'<Nonce>k__BackingField'
		IL_0006: ret
	} // end of method TokenRecord::get_Nonce

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_Nonce (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x262a
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string TokenRecord::'<Nonce>k__BackingField'
		IL_0007: ret
	} // end of method TokenRecord::set_Nonce

	.method public hidebysig specialname 
		instance int64 get_Timestamp () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2633
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_0006: ret
	} // end of method TokenRecord::get_Timestamp

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_Timestamp (
			int64 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x263b
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_0007: ret
	} // end of method TokenRecord::set_Timestamp

	.method public hidebysig virtual 
		instance string ToString () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2644
		// Header size: 12
		// Code size: 64 (0x40)
		.maxstack 2
		.locals init (
			[0] class [System.Runtime]System.Text.StringBuilder
		)

		IL_0000: newobj instance void [System.Runtime]System.Text.StringBuilder::.ctor()
		IL_0005: stloc.0
		IL_0006: ldloc.0
		IL_0007: ldstr "TokenRecord"
		IL_000c: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0011: pop
		IL_0012: ldloc.0
		IL_0013: ldstr " { "
		IL_0018: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_001d: pop
		IL_001e: ldarg.0
		IL_001f: ldloc.0
		IL_0020: call instance bool TokenRecord::PrintMembers(class [System.Runtime]System.Text.StringBuilder)
		IL_0025: brfalse.s IL_0030

		IL_0027: ldloc.0
		IL_0028: ldc.i4.s 32
		IL_002a: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(char)
		IL_002f: pop

		IL_0030: ldloc.0
		IL_0031: ldc.i4.s 125
		IL_0033: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(char)
		IL_0038: pop
		IL_0039: ldloc.0
		IL_003a: callvirt instance string [System.Runtime]System.Object::ToString()
		IL_003f: ret
	} // end of method TokenRecord::ToString

	.method private hidebysig 
		instance bool PrintMembers (
			class [System.Runtime]System.Text.StringBuilder builder
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2690
		// Header size: 12
		// Code size: 110 (0x6e)
		.maxstack 2
		.locals init (
			[0] valuetype [System.Runtime]System.DateTime,
			[1] int64
		)

		IL_0000: call void [System.Runtime]System.Runtime.CompilerServices.RuntimeHelpers::EnsureSufficientExecutionStack()
		IL_0005: ldarg.1
		IL_0006: ldstr "Expiry = "
		IL_000b: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0010: pop
		IL_0011: ldarg.1
		IL_0012: ldarg.0
		IL_0013: call instance valuetype [System.Runtime]System.DateTime TokenRecord::get_Expiry()
		IL_0018: stloc.0
		IL_0019: ldloca.s 0
		IL_001b: constrained. [System.Runtime]System.DateTime
		IL_0021: callvirt instance string [System.Runtime]System.Object::ToString()
		IL_0026: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_002b: pop
		IL_002c: ldarg.1
		IL_002d: ldstr ", Nonce = "
		IL_0032: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0037: pop
		IL_0038: ldarg.1
		IL_0039: ldarg.0
		IL_003a: call instance string TokenRecord::get_Nonce()
		IL_003f: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(object)
		IL_0044: pop
		IL_0045: ldarg.1
		IL_0046: ldstr ", Timestamp = "
		IL_004b: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0050: pop
		IL_0051: ldarg.1
		IL_0052: ldarg.0
		IL_0053: call instance int64 TokenRecord::get_Timestamp()
		IL_0058: stloc.1
		IL_0059: ldloca.s 1
		IL_005b: constrained. [System.Runtime]System.Int64
		IL_0061: callvirt instance string [System.Runtime]System.Object::ToString()
		IL_0066: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_006b: pop
		IL_006c: ldc.i4.1
		IL_006d: ret
	} // end of method TokenRecord::PrintMembers

	.method public hidebysig specialname static 
		bool op_Inequality (
			class TokenRecord left,
			class TokenRecord right
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x270a
		// Header size: 1
		// Code size: 11 (0xb)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: call bool TokenRecord::op_Equality(class TokenRecord, class TokenRecord)
		IL_0007: ldc.i4.0
		IL_0008: ceq
		IL_000a: ret
	} // end of method TokenRecord::op_Inequality

	.method public hidebysig specialname static 
		bool op_Equality (
			class TokenRecord left,
			class TokenRecord right
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2716
		// Header size: 1
		// Code size: 19 (0x13)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: beq.s IL_0011

		IL_0004: ldarg.0
		IL_0005: brfalse.s IL_000f

		IL_0007: ldarg.0
		IL_0008: ldarg.1
		IL_0009: callvirt instance bool TokenRecord::Equals(class TokenRecord)
		IL_000e: ret

		IL_000f: ldc.i4.0
		IL_0010: ret

		IL_0011: ldc.i4.1
		IL_0012: ret
	} // end of method TokenRecord::op_Equality

	.method public hidebysig virtual 
		instance int32 GetHashCode () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x272c
		// Header size: 12
		// Code size: 86 (0x56)
		.maxstack 3

		IL_0000: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<class [System.Runtime]System.Type>::get_Default()
		IL_0005: ldarg.0
		IL_0006: call instance class [System.Runtime]System.Type TokenRecord::get_EqualityContract()
		IL_000b: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<class [System.Runtime]System.Type>::GetHashCode(!0)
		IL_0010: ldc.i4 -1521134295
		IL_0015: mul
		IL_0016: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<valuetype [System.Runtime]System.DateTime>::get_Default()
		IL_001b: ldarg.0
		IL_001c: ldfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0021: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<valuetype [System.Runtime]System.DateTime>::GetHashCode(!0)
		IL_0026: add
		IL_0027: ldc.i4 -1521134295
		IL_002c: mul
		IL_002d: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0032: ldarg.0
		IL_0033: ldfld string TokenRecord::'<Nonce>k__BackingField'
		IL_0038: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::GetHashCode(!0)
		IL_003d: add
		IL_003e: ldc.i4 -1521134295
		IL_0043: mul
		IL_0044: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::get_Default()
		IL_0049: ldarg.0
		IL_004a: ldfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_004f: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::GetHashCode(!0)
		IL_0054: add
		IL_0055: ret
	} // end of method TokenRecord::GetHashCode

	.method public hidebysig virtual 
		instance bool Equals (
			object obj
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x278e
		// Header size: 1
		// Code size: 13 (0xd)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: isinst TokenRecord
		IL_0007: call instance bool TokenRecord::Equals(class TokenRecord)
		IL_000c: ret
	} // end of method TokenRecord::Equals

	.method public final hidebysig newslot virtual 
		instance bool Equals (
			class TokenRecord other
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x279c
		// Header size: 12
		// Code size: 101 (0x65)
		.maxstack 3

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: beq.s IL_0063

		IL_0004: ldarg.1
		IL_0005: brfalse.s IL_0061

		IL_0007: ldarg.0
		IL_0008: call instance class [System.Runtime]System.Type TokenRecord::get_EqualityContract()
		IL_000d: ldarg.1
		IL_000e: callvirt instance class [System.Runtime]System.Type TokenRecord::get_EqualityContract()
		IL_0013: call bool [System.Runtime]System.Type::op_Equality(class [System.Runtime]System.Type, class [System.Runtime]System.Type)
		IL_0018: brfalse.s IL_0061

		IL_001a: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<valuetype [System.Runtime]System.DateTime>::get_Default()
		IL_001f: ldarg.0
		IL_0020: ldfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0025: ldarg.1
		IL_0026: ldfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_002b: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<valuetype [System.Runtime]System.DateTime>::Equals(!0, !0)
		IL_0030: brfalse.s IL_0061

		IL_0032: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0037: ldarg.0
		IL_0038: ldfld string TokenRecord::'<Nonce>k__BackingField'
		IL_003d: ldarg.1
		IL_003e: ldfld string TokenRecord::'<Nonce>k__BackingField'
		IL_0043: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::Equals(!0, !0)
		IL_0048: brfalse.s IL_0061

		IL_004a: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::get_Default()
		IL_004f: ldarg.0
		IL_0050: ldfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_0055: ldarg.1
		IL_0056: ldfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_005b: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::Equals(!0, !0)
		IL_0060: ret

		IL_0061: ldc.i4.0
		IL_0062: ret

		IL_0063: ldc.i4.1
		IL_0064: ret
	} // end of method TokenRecord::Equals

	.method public hidebysig 
		instance class TokenRecord '<Clone>$' () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x280d
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: newobj instance void TokenRecord::.ctor(class TokenRecord)
		IL_0006: ret
	} // end of method TokenRecord::'<Clone>$'

	.method private hidebysig specialname rtspecialname 
		instance void .ctor (
			class TokenRecord original
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2815
		// Header size: 1
		// Code size: 43 (0x2b)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call instance void [System.Runtime]System.Object::.ctor()
		IL_0006: ldarg.0
		IL_0007: ldarg.1
		IL_0008: ldfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_000d: stfld valuetype [System.Runtime]System.DateTime TokenRecord::'<Expiry>k__BackingField'
		IL_0012: ldarg.0
		IL_0013: ldarg.1
		IL_0014: ldfld string TokenRecord::'<Nonce>k__BackingField'
		IL_0019: stfld string TokenRecord::'<Nonce>k__BackingField'
		IL_001e: ldarg.0
		IL_001f: ldarg.1
		IL_0020: ldfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_0025: stfld int64 TokenRecord::'<Timestamp>k__BackingField'
		IL_002a: ret
	} // end of method TokenRecord::.ctor

	.method public hidebysig 
		instance void Deconstruct (
			[out] valuetype [System.Runtime]System.DateTime& Expiry,
			[out] string& Nonce,
			[out] int64& Timestamp
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2841
		// Header size: 1
		// Code size: 29 (0x1d)
		.maxstack 8

		IL_0000: ldarg.1
		IL_0001: ldarg.0
		IL_0002: call instance valuetype [System.Runtime]System.DateTime TokenRecord::get_Expiry()
		IL_0007: stobj [System.Runtime]System.DateTime
		IL_000c: ldarg.2
		IL_000d: ldarg.0
		IL_000e: call instance string TokenRecord::get_Nonce()
		IL_0013: stind.ref
		IL_0014: ldarg.3
		IL_0015: ldarg.0
		IL_0016: call instance int64 TokenRecord::get_Timestamp()
		IL_001b: stind.i8
		IL_001c: ret
	} // end of method TokenRecord::Deconstruct

	// Properties
	.property instance class [System.Runtime]System.Type EqualityContract()
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		.get instance class [System.Runtime]System.Type TokenRecord::get_EqualityContract()
	}
	.property instance valuetype [System.Runtime]System.DateTime Expiry()
	{
		.get instance valuetype [System.Runtime]System.DateTime TokenRecord::get_Expiry()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) TokenRecord::set_Expiry(valuetype [System.Runtime]System.DateTime)
	}
	.property instance string Nonce()
	{
		.get instance string TokenRecord::get_Nonce()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) TokenRecord::set_Nonce(string)
	}
	.property instance int64 Timestamp()
	{
		.get instance int64 TokenRecord::get_Timestamp()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) TokenRecord::set_Timestamp(int64)
	}

} // end of class TokenRecord

.class private auto ansi sealed beforefieldinit Capability
	extends [System.Runtime]System.Object
	implements class [System.Runtime]System.IEquatable`1<class Capability>
{
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
		01 00 01 00 00
	)
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
		01 00 00 00 00
	)
	.interfaceimpl type class [System.Runtime]System.IEquatable`1<class Capability>
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableAttribute::.ctor(uint8) = (
			01 00 00 00 00
		)

	// Fields
	.field private initonly string '<r>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly string '<t>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly string '<n>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly int64 '<ts>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	.field private initonly string '<sig>k__BackingField'
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)

	// Methods
	.method public hidebysig specialname rtspecialname 
		instance void .ctor (
			string r,
			string t,
			string n,
			int64 ts,
			string sig
		) cil managed 
	{
		// Method begins at RVA 0x285f
		// Header size: 1
		// Code size: 44 (0x2c)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string Capability::'<r>k__BackingField'
		IL_0007: ldarg.0
		IL_0008: ldarg.2
		IL_0009: stfld string Capability::'<t>k__BackingField'
		IL_000e: ldarg.0
		IL_000f: ldarg.3
		IL_0010: stfld string Capability::'<n>k__BackingField'
		IL_0015: ldarg.0
		IL_0016: ldarg.s ts
		IL_0018: stfld int64 Capability::'<ts>k__BackingField'
		IL_001d: ldarg.0
		IL_001e: ldarg.s sig
		IL_0020: stfld string Capability::'<sig>k__BackingField'
		IL_0025: ldarg.0
		IL_0026: call instance void [System.Runtime]System.Object::.ctor()
		IL_002b: ret
	} // end of method Capability::.ctor

	.method private hidebysig specialname 
		instance class [System.Runtime]System.Type get_EqualityContract () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x288c
		// Header size: 1
		// Code size: 11 (0xb)
		.maxstack 8

		IL_0000: ldtoken Capability
		IL_0005: call class [System.Runtime]System.Type [System.Runtime]System.Type::GetTypeFromHandle(valuetype [System.Runtime]System.RuntimeTypeHandle)
		IL_000a: ret
	} // end of method Capability::get_EqualityContract

	.method public hidebysig specialname 
		instance string get_r () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2898
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld string Capability::'<r>k__BackingField'
		IL_0006: ret
	} // end of method Capability::get_r

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_r (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28a0
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string Capability::'<r>k__BackingField'
		IL_0007: ret
	} // end of method Capability::set_r

	.method public hidebysig specialname 
		instance string get_t () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28a9
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld string Capability::'<t>k__BackingField'
		IL_0006: ret
	} // end of method Capability::get_t

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_t (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28b1
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string Capability::'<t>k__BackingField'
		IL_0007: ret
	} // end of method Capability::set_t

	.method public hidebysig specialname 
		instance string get_n () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28ba
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld string Capability::'<n>k__BackingField'
		IL_0006: ret
	} // end of method Capability::get_n

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_n (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28c2
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string Capability::'<n>k__BackingField'
		IL_0007: ret
	} // end of method Capability::set_n

	.method public hidebysig specialname 
		instance int64 get_ts () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28cb
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld int64 Capability::'<ts>k__BackingField'
		IL_0006: ret
	} // end of method Capability::get_ts

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_ts (
			int64 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28d3
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld int64 Capability::'<ts>k__BackingField'
		IL_0007: ret
	} // end of method Capability::set_ts

	.method public hidebysig specialname 
		instance string get_sig () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28dc
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldfld string Capability::'<sig>k__BackingField'
		IL_0006: ret
	} // end of method Capability::get_sig

	.method public hidebysig specialname 
		instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) set_sig (
			string 'value'
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28e4
		// Header size: 1
		// Code size: 8 (0x8)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: stfld string Capability::'<sig>k__BackingField'
		IL_0007: ret
	} // end of method Capability::set_sig

	.method public hidebysig virtual 
		instance string ToString () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x28f0
		// Header size: 12
		// Code size: 64 (0x40)
		.maxstack 2
		.locals init (
			[0] class [System.Runtime]System.Text.StringBuilder
		)

		IL_0000: newobj instance void [System.Runtime]System.Text.StringBuilder::.ctor()
		IL_0005: stloc.0
		IL_0006: ldloc.0
		IL_0007: ldstr "Capability"
		IL_000c: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0011: pop
		IL_0012: ldloc.0
		IL_0013: ldstr " { "
		IL_0018: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_001d: pop
		IL_001e: ldarg.0
		IL_001f: ldloc.0
		IL_0020: call instance bool Capability::PrintMembers(class [System.Runtime]System.Text.StringBuilder)
		IL_0025: brfalse.s IL_0030

		IL_0027: ldloc.0
		IL_0028: ldc.i4.s 32
		IL_002a: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(char)
		IL_002f: pop

		IL_0030: ldloc.0
		IL_0031: ldc.i4.s 125
		IL_0033: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(char)
		IL_0038: pop
		IL_0039: ldloc.0
		IL_003a: callvirt instance string [System.Runtime]System.Object::ToString()
		IL_003f: ret
	} // end of method Capability::ToString

	.method private hidebysig 
		instance bool PrintMembers (
			class [System.Runtime]System.Text.StringBuilder builder
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x293c
		// Header size: 12
		// Code size: 146 (0x92)
		.maxstack 2
		.locals init (
			[0] int64
		)

		IL_0000: call void [System.Runtime]System.Runtime.CompilerServices.RuntimeHelpers::EnsureSufficientExecutionStack()
		IL_0005: ldarg.1
		IL_0006: ldstr "r = "
		IL_000b: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0010: pop
		IL_0011: ldarg.1
		IL_0012: ldarg.0
		IL_0013: call instance string Capability::get_r()
		IL_0018: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(object)
		IL_001d: pop
		IL_001e: ldarg.1
		IL_001f: ldstr ", t = "
		IL_0024: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0029: pop
		IL_002a: ldarg.1
		IL_002b: ldarg.0
		IL_002c: call instance string Capability::get_t()
		IL_0031: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(object)
		IL_0036: pop
		IL_0037: ldarg.1
		IL_0038: ldstr ", n = "
		IL_003d: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0042: pop
		IL_0043: ldarg.1
		IL_0044: ldarg.0
		IL_0045: call instance string Capability::get_n()
		IL_004a: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(object)
		IL_004f: pop
		IL_0050: ldarg.1
		IL_0051: ldstr ", ts = "
		IL_0056: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_005b: pop
		IL_005c: ldarg.1
		IL_005d: ldarg.0
		IL_005e: call instance int64 Capability::get_ts()
		IL_0063: stloc.0
		IL_0064: ldloca.s 0
		IL_0066: constrained. [System.Runtime]System.Int64
		IL_006c: callvirt instance string [System.Runtime]System.Object::ToString()
		IL_0071: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0076: pop
		IL_0077: ldarg.1
		IL_0078: ldstr ", sig = "
		IL_007d: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(string)
		IL_0082: pop
		IL_0083: ldarg.1
		IL_0084: ldarg.0
		IL_0085: call instance string Capability::get_sig()
		IL_008a: callvirt instance class [System.Runtime]System.Text.StringBuilder [System.Runtime]System.Text.StringBuilder::Append(object)
		IL_008f: pop
		IL_0090: ldc.i4.1
		IL_0091: ret
	} // end of method Capability::PrintMembers

	.method public hidebysig specialname static 
		bool op_Inequality (
			class Capability left,
			class Capability right
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x29da
		// Header size: 1
		// Code size: 11 (0xb)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: call bool Capability::op_Equality(class Capability, class Capability)
		IL_0007: ldc.i4.0
		IL_0008: ceq
		IL_000a: ret
	} // end of method Capability::op_Inequality

	.method public hidebysig specialname static 
		bool op_Equality (
			class Capability left,
			class Capability right
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x29e6
		// Header size: 1
		// Code size: 19 (0x13)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: beq.s IL_0011

		IL_0004: ldarg.0
		IL_0005: brfalse.s IL_000f

		IL_0007: ldarg.0
		IL_0008: ldarg.1
		IL_0009: callvirt instance bool Capability::Equals(class Capability)
		IL_000e: ret

		IL_000f: ldc.i4.0
		IL_0010: ret

		IL_0011: ldc.i4.1
		IL_0012: ret
	} // end of method Capability::op_Equality

	.method public hidebysig virtual 
		instance int32 GetHashCode () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x29fc
		// Header size: 12
		// Code size: 132 (0x84)
		.maxstack 3

		IL_0000: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<class [System.Runtime]System.Type>::get_Default()
		IL_0005: ldarg.0
		IL_0006: call instance class [System.Runtime]System.Type Capability::get_EqualityContract()
		IL_000b: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<class [System.Runtime]System.Type>::GetHashCode(!0)
		IL_0010: ldc.i4 -1521134295
		IL_0015: mul
		IL_0016: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_001b: ldarg.0
		IL_001c: ldfld string Capability::'<r>k__BackingField'
		IL_0021: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::GetHashCode(!0)
		IL_0026: add
		IL_0027: ldc.i4 -1521134295
		IL_002c: mul
		IL_002d: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0032: ldarg.0
		IL_0033: ldfld string Capability::'<t>k__BackingField'
		IL_0038: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::GetHashCode(!0)
		IL_003d: add
		IL_003e: ldc.i4 -1521134295
		IL_0043: mul
		IL_0044: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0049: ldarg.0
		IL_004a: ldfld string Capability::'<n>k__BackingField'
		IL_004f: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::GetHashCode(!0)
		IL_0054: add
		IL_0055: ldc.i4 -1521134295
		IL_005a: mul
		IL_005b: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::get_Default()
		IL_0060: ldarg.0
		IL_0061: ldfld int64 Capability::'<ts>k__BackingField'
		IL_0066: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::GetHashCode(!0)
		IL_006b: add
		IL_006c: ldc.i4 -1521134295
		IL_0071: mul
		IL_0072: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0077: ldarg.0
		IL_0078: ldfld string Capability::'<sig>k__BackingField'
		IL_007d: callvirt instance int32 class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::GetHashCode(!0)
		IL_0082: add
		IL_0083: ret
	} // end of method Capability::GetHashCode

	.method public hidebysig virtual 
		instance bool Equals (
			object obj
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2a8c
		// Header size: 1
		// Code size: 13 (0xd)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: isinst Capability
		IL_0007: call instance bool Capability::Equals(class Capability)
		IL_000c: ret
	} // end of method Capability::Equals

	.method public final hidebysig newslot virtual 
		instance bool Equals (
			class Capability other
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.NullableContextAttribute::.ctor(uint8) = (
			01 00 02 00 00
		)
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2a9c
		// Header size: 12
		// Code size: 155 (0x9b)
		.maxstack 3

		IL_0000: ldarg.0
		IL_0001: ldarg.1
		IL_0002: beq IL_0099

		IL_0007: ldarg.1
		IL_0008: brfalse IL_0097

		IL_000d: ldarg.0
		IL_000e: call instance class [System.Runtime]System.Type Capability::get_EqualityContract()
		IL_0013: ldarg.1
		IL_0014: callvirt instance class [System.Runtime]System.Type Capability::get_EqualityContract()
		IL_0019: call bool [System.Runtime]System.Type::op_Equality(class [System.Runtime]System.Type, class [System.Runtime]System.Type)
		IL_001e: brfalse.s IL_0097

		IL_0020: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0025: ldarg.0
		IL_0026: ldfld string Capability::'<r>k__BackingField'
		IL_002b: ldarg.1
		IL_002c: ldfld string Capability::'<r>k__BackingField'
		IL_0031: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::Equals(!0, !0)
		IL_0036: brfalse.s IL_0097

		IL_0038: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_003d: ldarg.0
		IL_003e: ldfld string Capability::'<t>k__BackingField'
		IL_0043: ldarg.1
		IL_0044: ldfld string Capability::'<t>k__BackingField'
		IL_0049: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::Equals(!0, !0)
		IL_004e: brfalse.s IL_0097

		IL_0050: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0055: ldarg.0
		IL_0056: ldfld string Capability::'<n>k__BackingField'
		IL_005b: ldarg.1
		IL_005c: ldfld string Capability::'<n>k__BackingField'
		IL_0061: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::Equals(!0, !0)
		IL_0066: brfalse.s IL_0097

		IL_0068: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::get_Default()
		IL_006d: ldarg.0
		IL_006e: ldfld int64 Capability::'<ts>k__BackingField'
		IL_0073: ldarg.1
		IL_0074: ldfld int64 Capability::'<ts>k__BackingField'
		IL_0079: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<int64>::Equals(!0, !0)
		IL_007e: brfalse.s IL_0097

		IL_0080: call class [System.Collections]System.Collections.Generic.EqualityComparer`1<!0> class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::get_Default()
		IL_0085: ldarg.0
		IL_0086: ldfld string Capability::'<sig>k__BackingField'
		IL_008b: ldarg.1
		IL_008c: ldfld string Capability::'<sig>k__BackingField'
		IL_0091: callvirt instance bool class [System.Collections]System.Collections.Generic.EqualityComparer`1<string>::Equals(!0, !0)
		IL_0096: ret

		IL_0097: ldc.i4.0
		IL_0098: ret

		IL_0099: ldc.i4.1
		IL_009a: ret
	} // end of method Capability::Equals

	.method public hidebysig 
		instance class Capability '<Clone>$' () cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2b43
		// Header size: 1
		// Code size: 7 (0x7)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: newobj instance void Capability::.ctor(class Capability)
		IL_0006: ret
	} // end of method Capability::'<Clone>$'

	.method private hidebysig specialname rtspecialname 
		instance void .ctor (
			class Capability original
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2b4c
		// Header size: 12
		// Code size: 67 (0x43)
		.maxstack 2

		IL_0000: ldarg.0
		IL_0001: call instance void [System.Runtime]System.Object::.ctor()
		IL_0006: ldarg.0
		IL_0007: ldarg.1
		IL_0008: ldfld string Capability::'<r>k__BackingField'
		IL_000d: stfld string Capability::'<r>k__BackingField'
		IL_0012: ldarg.0
		IL_0013: ldarg.1
		IL_0014: ldfld string Capability::'<t>k__BackingField'
		IL_0019: stfld string Capability::'<t>k__BackingField'
		IL_001e: ldarg.0
		IL_001f: ldarg.1
		IL_0020: ldfld string Capability::'<n>k__BackingField'
		IL_0025: stfld string Capability::'<n>k__BackingField'
		IL_002a: ldarg.0
		IL_002b: ldarg.1
		IL_002c: ldfld int64 Capability::'<ts>k__BackingField'
		IL_0031: stfld int64 Capability::'<ts>k__BackingField'
		IL_0036: ldarg.0
		IL_0037: ldarg.1
		IL_0038: ldfld string Capability::'<sig>k__BackingField'
		IL_003d: stfld string Capability::'<sig>k__BackingField'
		IL_0042: ret
	} // end of method Capability::.ctor

	.method public hidebysig 
		instance void Deconstruct (
			[out] string& r,
			[out] string& t,
			[out] string& n,
			[out] int64& ts,
			[out] string& sig
		) cil managed 
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		// Method begins at RVA 0x2b9b
		// Header size: 1
		// Code size: 43 (0x2b)
		.maxstack 8

		IL_0000: ldarg.1
		IL_0001: ldarg.0
		IL_0002: call instance string Capability::get_r()
		IL_0007: stind.ref
		IL_0008: ldarg.2
		IL_0009: ldarg.0
		IL_000a: call instance string Capability::get_t()
		IL_000f: stind.ref
		IL_0010: ldarg.3
		IL_0011: ldarg.0
		IL_0012: call instance string Capability::get_n()
		IL_0017: stind.ref
		IL_0018: ldarg.s ts
		IL_001a: ldarg.0
		IL_001b: call instance int64 Capability::get_ts()
		IL_0020: stind.i8
		IL_0021: ldarg.s sig
		IL_0023: ldarg.0
		IL_0024: call instance string Capability::get_sig()
		IL_0029: stind.ref
		IL_002a: ret
	} // end of method Capability::Deconstruct

	// Properties
	.property instance class [System.Runtime]System.Type EqualityContract()
	{
		.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
			01 00 00 00
		)
		.get instance class [System.Runtime]System.Type Capability::get_EqualityContract()
	}
	.property instance string r()
	{
		.get instance string Capability::get_r()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) Capability::set_r(string)
	}
	.property instance string t()
	{
		.get instance string Capability::get_t()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) Capability::set_t(string)
	}
	.property instance string n()
	{
		.get instance string Capability::get_n()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) Capability::set_n(string)
	}
	.property instance int64 ts()
	{
		.get instance int64 Capability::get_ts()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) Capability::set_ts(int64)
	}
	.property instance string sig()
	{
		.get instance string Capability::get_sig()
		.set instance void modreq([System.Runtime]System.Runtime.CompilerServices.IsExternalInit) Capability::set_sig(string)
	}

} // end of class Capability

.class private auto ansi sealed '<PrivateImplementationDetails>'
	extends [System.Runtime]System.Object
{
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)
	// Methods
	.method assembly hidebysig static 
		valuetype [System.Runtime]System.ReadOnlySpan`1<!!TElement> InlineArrayAsReadOnlySpan<TBuffer, TElement> (
			[in] !!TBuffer& buffer,
			int32 length
		) cil managed 
	{
		.param [1]
			.custom instance void [System.Runtime]System.Runtime.CompilerServices.IsReadOnlyAttribute::.ctor() = (
				01 00 00 00
			)
		// Method begins at RVA 0x2bc7
		// Header size: 1
		// Code size: 18 (0x12)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call !!0& [System.Runtime]System.Runtime.CompilerServices.Unsafe::AsRef<!!TBuffer>(!!0&)
		IL_0006: call !!1& [System.Runtime]System.Runtime.CompilerServices.Unsafe::As<!!TBuffer, !!TElement>(!!0&)
		IL_000b: ldarg.1
		IL_000c: call valuetype [System.Runtime]System.ReadOnlySpan`1<!!0> [System.Runtime]System.Runtime.InteropServices.MemoryMarshal::CreateReadOnlySpan<!!TElement>(!!0&, int32)
		IL_0011: ret
	} // end of method '<PrivateImplementationDetails>'::InlineArrayAsReadOnlySpan

	.method assembly hidebysig static 
		!!TElement& InlineArrayElementRef<TBuffer, TElement> (
			!!TBuffer& buffer,
			int32 index
		) cil managed 
	{
		// Method begins at RVA 0x2bda
		// Header size: 1
		// Code size: 13 (0xd)
		.maxstack 8

		IL_0000: ldarg.0
		IL_0001: call !!1& [System.Runtime]System.Runtime.CompilerServices.Unsafe::As<!!TBuffer, !!TElement>(!!0&)
		IL_0006: ldarg.1
		IL_0007: call !!0& [System.Runtime]System.Runtime.CompilerServices.Unsafe::Add<!!TElement>(!!0&, int32)
		IL_000c: ret
	} // end of method '<PrivateImplementationDetails>'::InlineArrayElementRef

} // end of class <PrivateImplementationDetails>

.class private auto ansi sealed beforefieldinit '<>y__InlineArray4`1'<T>
	extends [System.Runtime]System.ValueType
{
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.InlineArrayAttribute::.ctor(int32) = (
		01 00 04 00 00 00 00 00
	)
	// Fields
	.field private !T _element0
	.custom instance void [System.Runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = (
		01 00 00 00
	)

} // end of class <>y__InlineArray4`1

You are not using the latest version of the tool, please update.
Latest version is '10.1.0.8386' (yours is '9.1.0.7988')
