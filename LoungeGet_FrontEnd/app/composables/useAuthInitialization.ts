let resolveAuthReady!: () => void;

const authReady = new Promise<void>((resolve) => {
	resolveAuthReady = resolve;
});

export function useAuthInitialization() {
	return { authReady, resolveAuthReady };
}
