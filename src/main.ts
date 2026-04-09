function sayHello(name: string) {
  return `Hello, ${name}`;
}

document.getElementById("app")!.innerText = sayHello("World");